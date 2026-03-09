from pathlib import Path
import requests
import pandas as pd

RAW_DIR = Path("data/raw")
CLEAN_DIR = Path("data/cleaned")
RAW_DIR.mkdir(parents=True, exist_ok=True)
CLEAN_DIR.mkdir(parents=True, exist_ok=True)

FORECAST_URL = "https://api.weather.gc.ca/collections/aqhi-forecasts-realtime/items?f=json&limit=5000"

response = requests.get(FORECAST_URL, timeout=30)
response.raise_for_status()
data = response.json()

df = pd.json_normalize(data["features"])

# Filter Edmonton rows
edmonton_df = df[
    df["properties.location_name_en"].str.contains("Edmonton", case=False, na=False)
].copy()

# Select the correct forecast fields
final_df = edmonton_df[
    [
        "properties.location_name_en",
        "properties.publication_datetime",
        "properties.forecast_datetime",
        "properties.aqhi",
        "properties.forecast_type"
    ]
].copy()

# Rename columns
final_df.columns = [
    "location_name",
    "publication_datetime",
    "forecast_datetime",
    "forecast_aqhi",
    "forecast_type"
]

# Convert types
final_df["publication_datetime"] = pd.to_datetime(final_df["publication_datetime"], utc=True)
final_df["forecast_datetime"] = pd.to_datetime(final_df["forecast_datetime"], utc=True)
final_df["forecast_aqhi"] = pd.to_numeric(final_df["forecast_aqhi"], errors="coerce")

# Remove rows without forecast value
final_df = final_df.dropna(subset=["forecast_aqhi"])

# Sort data
final_df = final_df.sort_values(["publication_datetime", "forecast_datetime"])

# Save
output_file = CLEAN_DIR / "edmonton_aqhi_forecast.csv"
final_df.to_csv(output_file, index=False)

print("Saved:", output_file)
print(final_df.head(10))
print("\nMissing values:")
print(final_df.isna().sum())
print("\nRows:", len(final_df))