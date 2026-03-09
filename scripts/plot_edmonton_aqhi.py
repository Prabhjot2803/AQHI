import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/cleaned/edmonton_aqhi_observations.csv")

# Convert datetime column
df["observation_datetime"] = pd.to_datetime(df["observation_datetime"])

# Create figure
plt.figure(figsize=(12,5))

# Plot AQHI line
plt.plot(
    df["observation_datetime"],
    df["aqhi"],
    marker="o",
    linewidth=2
)

# Improve readability
plt.grid(True)
plt.xlabel("Time")
plt.ylabel("AQHI")
plt.title("Edmonton AQHI Observations")

plt.xticks(rotation=45)

plt.tight_layout()

# Show plot
plt.savefig("figures/edmonton_aqhi_timeseries.png")
plt.show()