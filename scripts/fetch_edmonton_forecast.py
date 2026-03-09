import requests
import pandas as pd
from pathlib import Path

# Output folder
output_folder = Path("data/cleaned")
output_folder.mkdir(parents=True, exist_ok=True)

# Forecast API
forecast_url = "https://api.weather.gc.ca/collections/aqhi-forecasts-realtime/items?f=json&limit=5000"

# Download data
forecast_data = requests.get(forecast_url, timeout=30).json()
forecast_df = pd.json_normalize(forecast_data["features"])

print("Columns:\n", forecast_df.columns.tolist())

# Filter Edmonton
edmonton_df = forecast_df[
    forecast_df["properties.location_name_en"].str.contains("Edmonton", case=False, na=False)
].copy()

print("\nEdmonton rows found:", len(edmonton_df))

# Keep useful columns
cols_to_keep = [
    "properties.location_name_en",
    "properties.publication_datetime",
    "properties.forecast_period.period_1.aqhi",
    "properties.forecast_period.period_2.aqhi",
    "properties.forecast_period.period_3.aqhi",
    "properties.forecast_period.period_4.aqhi",
    "properties.forecast_period.period_5.aqhi",
]

available_cols = [c for c in cols_to_keep if c in edmonton_df.columns]

final_df = edmonton_df[available_cols].copy()

# Rename columns safely
rename_map = {
    "properties.location_name_en": "location_name",
    "properties.publication_datetime": "publication_datetime",
    "properties.forecast_period.period_1.aqhi": "forecast_period_1",
    "properties.forecast_period.period_2.aqhi": "forecast_period_2",
    "properties.forecast_period.period_3.aqhi": "forecast_period_3",
    "properties.forecast_period.period_4.aqhi": "forecast_period_4",
    "properties.forecast_period.period_5.aqhi": "forecast_period_5",
}

final_df = final_df.rename(columns=rename_map)

if "publication_datetime" in final_df.columns:
    final_df["publication_datetime"] = pd.to_datetime(final_df["publication_datetime"])

output_file = output_folder / "edmonton_aqhi_forecast.csv"
final_df.to_csv(output_file, index=False)

print("\nSaved successfully to:", output_file)
print(final_df.head())