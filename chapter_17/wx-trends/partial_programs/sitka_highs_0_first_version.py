from pathlib import Path
import csv
from pprint import pprint

data_dir = Path(__file__).parent / "data"
path = data_dir / "wx_sitka_2025-07.csv"

lines = path.read_text(encoding="utf-8").splitlines()
reader = csv.DictReader(lines)

for row in reader:
    pprint(row)
    break
