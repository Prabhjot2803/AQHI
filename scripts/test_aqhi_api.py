import requests
import pandas as pd
from pathlib import Path

output_folder = Path("data/cleaned")
output_folder.mkdir(parents=True, exist_ok=True)

obs_url = "https://api.weather.gc.ca/collections/aqhi-observations-realtime/items?f=json&limit=5000"

obs_data = requests.get(obs_url, timeout=30).json()
obs_df = pd.json_normalize(obs_data["features"])

edmonton_df = obs_df[
    obs_df["properties.location_name_en"].str.contains("Edmonton", case=False, na=False)
].copy()

final_df = edmonton_df[[
    "properties.location_name_en",
    "properties.observation_datetime",
    "properties.aqhi",
    "properties.latest"
]].copy()

final_df.columns = ["location_name", "observation_datetime", "aqhi", "latest"]

final_df["observation_datetime"] = pd.to_datetime(final_df["observation_datetime"])
final_df = final_df.sort_values("observation_datetime")

output_file = output_folder / "edmonton_aqhi_observations.csv"
final_df.to_csv(output_file, index=False)

print(final_df)
print("\nSaved successfully to:", output_file)