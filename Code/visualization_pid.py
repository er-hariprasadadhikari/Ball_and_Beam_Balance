import pandas as pd
import matplotlib.pyplot as plt

# Load CSV file
df = pd.read_csv("pid_log.csv")

# Convert columns to correct data types
df["Time (s)"] = pd.to_numeric(df["Time (s)"], errors="coerce")
df["Distance (cm)"] = pd.to_numeric(df["Distance (cm)"], errors="coerce")
df["Setpoint (cm)"] = pd.to_numeric(df["Setpoint (cm)"], errors="coerce")

# Drop NaNs and filter out outliers
df.dropna(inplace=True)
df = df[df["Distance (cm)"] < 100]

# Apply 5-point moving average
df["Smoothed Distance"] = df["Distance (cm)"].rolling(window=5).mean()
df.dropna(inplace=True)  # Drop NaNs from the smoothing

# Create subplots
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10), sharex=True)

# Plot 1: Raw signal
ax1.plot(df["Time (s)"], df["Distance (cm)"], label="Raw Distance", color="blue")
ax1.plot(df["Time (s)"], df["Setpoint (cm)"], label="Setpoint", color="red", linestyle="--")
ax1.set_title("Raw PID Response")
ax1.set_ylabel("Distance (cm)")
ax1.legend()
ax1.grid(True)

# Plot 2: Smoothed signal
ax2.plot(df["Time (s)"], df["Smoothed Distance"], label="Smoothed Distance", color="green")
ax2.plot(df["Time (s)"], df["Setpoint (cm)"], label="Setpoint", color="red", linestyle="--")
ax2.set_title("Smoothed PID Response")
ax2.set_xlabel("Time (s)")
ax2.set_ylabel("Distance (cm)")
ax2.legend()
ax2.grid(True)

# Layout and show
plt.tight_layout()
plt.show()
