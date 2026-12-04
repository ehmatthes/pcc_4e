from pathlib import Path
import csv
from pprint import pprint

data_dir = Path(__file__).parent / "data"
path = data_dir / "wx_sitka_2025-07.csv"

lines = path.read_text(encoding="utf-8").splitlines()
reader = csv.DictReader(lines)

# Extract weather data from data file.
highs = []
for row in reader:
    high = int(row["TMAX"])
    highs.append(high)

print(highs)
