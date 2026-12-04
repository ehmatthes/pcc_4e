from pathlib import Path
import json

# Read data as a string and convert to a Python object.
data_dir = Path(__file__).parent / "data"
path = data_dir / "eq_1_day_m1.geojson"

contents = path.read_text(encoding="utf-8")
all_eq_data = json.loads(contents)

# Write a more readable version of the data file.
path_readable = data_dir / "readable_eq_data.json"
readable_contents = json.dumps(all_eq_data, indent=4)
path_readable.write_text(readable_contents, encoding="utf-8")
