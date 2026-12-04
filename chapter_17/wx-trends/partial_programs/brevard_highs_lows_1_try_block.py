from pathlib import Path
import csv
from datetime import date
import matplotlib.pyplot as plt

data_dir = Path(__file__).parent / "data"
path = data_dir / "wx_brevard_2025.csv"

lines = path.read_text(encoding="utf-8").splitlines()
reader = csv.DictReader(lines)

# Extract weather data from data file.
dates, highs, lows = [], [], []
for row in reader:
    current_date = date.fromisoformat(row["DATE"])
    try:
        high = int(row["TMAX"])
        low = int(row["TMIN"])
    except ValueError:
        print(f"Missing data: {current_date}")
    else:
        dates.append(current_date)
        highs.append(high)
        lows.append(low)

# Plot the weather data.
plt.style.use("seaborn-v0_8-darkgrid")
fig, ax = plt.subplots(figsize=(1500, 900, "px"))
ax.plot(dates, highs, color="red", alpha=0.5)
ax.plot(dates, lows, color="blue", alpha=0.5)
ax.fill_between(dates, highs, lows, facecolor="blue", alpha=0.1)

# Format plot.
title = "Daily High and Low Temperatures, 2025\nBrevard, NC"
ax.set_title(title, fontsize=24)
fig.autofmt_xdate()
ax.set_ylabel("Temperature (F)", fontsize=16)
ax.tick_params(labelsize=16)

plt.show()
