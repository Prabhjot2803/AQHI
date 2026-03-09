from pathlib import Path
import requests
import pandas as pd

RAW_DIR = Path("data/raw")
CLEAN_DIR = Path("data/cleaned")
RAW_DIR.mkdir(parents=True, exist_ok=True)
CLEAN_DIR.mkdir(parents=True, exist_ok=True)

OBS_URL = "https://api.weather.gc.ca/collections/aqhi-observations-realtime/items?f=json&limit=5000"

response = requests.get(OBS_URL, timeout=30)
response.raise_for_status()
data = response.json()

# Save raw JSON if wanted later
pd.json_normalize(data["features"]).to_csv(RAW_DIR / "aqhi_observations_raw.csv", index=False)

df = pd.json_normalize(data["features"])

edmonton_df = df[
    df["properties.location_name_en"].str.contains("Edmonton", case=False, na=False)
].copy()

final_df = edmonton_df[
    [
        "properties.location_name_en",
        "properties.observation_datetime",
        "properties.aqhi",
        "properties.latest",
    ]
].copy()

final_df.columns = [
    "location_name",
    "observation_datetime",
    "aqhi",
    "latest",
]

final_df["observation_datetime"] = pd.to_datetime(final_df["observation_datetime"], utc=True)
final_df["aqhi"] = pd.to_numeric(final_df["aqhi"], errors="coerce")
final_df = final_df.sort_values("observation_datetime")

final_df.to_csv(CLEAN_DIR / "edmonton_aqhi_observations.csv", index=False)

print("Saved:", CLEAN_DIR / "edmonton_aqhi_observations.csv")
print(final_df.head())
print(final_df.tail())