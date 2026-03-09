from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

FIG_DIR = Path("figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv("data/cleaned/edmonton_aqhi_observations.csv")
df["observation_datetime"] = pd.to_datetime(df["observation_datetime"], utc=True)
df = df.sort_values("observation_datetime")

plt.figure(figsize=(12, 5))
plt.plot(df["observation_datetime"], df["aqhi"], marker="o", linewidth=2)
plt.grid(True)
plt.xlabel("Time (UTC)")
plt.ylabel("AQHI")
plt.title("Edmonton AQHI Observations")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(FIG_DIR / "edmonton_aqhi_observations.png", dpi=300)
plt.show()