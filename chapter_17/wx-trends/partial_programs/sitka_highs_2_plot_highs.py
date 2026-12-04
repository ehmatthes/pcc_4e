from pathlib import Path
import csv
import matplotlib.pyplot as plt

data_dir = Path(__file__).parent / "data"
path = data_dir / "wx_sitka_2025-07.csv"

lines = path.read_text(encoding="utf-8").splitlines()
reader = csv.DictReader(lines)

# Extract weather data from data file.
highs = []
for row in reader:
    high = int(row["TMAX"])
    highs.append(high)

# Plot the weather data.
plt.style.use("seaborn-v0_8-darkgrid")
fig, ax = plt.subplots(figsize=(1500, 900, "px"))
ax.plot(highs, color="red")

# Format plot.
ax.set_title("Daily High Temperatures, July 2025", fontsize=24)
ax.set_ylabel("Temperature (F)", fontsize=16)
ax.tick_params(labelsize=16)

plt.show()
