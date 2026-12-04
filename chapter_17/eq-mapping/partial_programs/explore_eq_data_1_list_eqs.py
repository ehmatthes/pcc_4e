from pathlib import Path
import json

# Read data as a string and convert to a Python object.
data_dir = Path(__file__).parent / "data"
path = data_dir / "eq_1_day_m1.geojson"

contents = path.read_text(encoding="utf-8")
all_eq_data = json.loads(contents)

# Process all earthquakes in the dataset.
all_eqs = all_eq_data["features"]
print(len(all_eqs))
