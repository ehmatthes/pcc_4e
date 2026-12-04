from pathlib import Path
import json
import plotly.express as px

# Read data as a string and convert to a Python object.
data_dir = Path(__file__).parent / "data"
path = data_dir / "eq_30_day_m1.geojson"

contents = path.read_text(encoding="utf-8")
all_eq_data = json.loads(contents)

# Process all earthquakes in the dataset.
all_eqs = all_eq_data["features"]

mags, lons, lats = [], [], []
for eq in all_eqs:
    mag = eq["properties"]["mag"]
    lon = eq["geometry"]["coordinates"][0]
    lat = eq["geometry"]["coordinates"][1]

    mags.append(mag)
    lons.append(lon)
    lats.append(lat)

# Map all earthquake events.
fig = px.scatter_geo(
    lat=lats,
    lon=lons,
    size=mags,
    color=mags,
    color_continuous_scale="Algae",
    labels={"color": "Magnitude"},
    projection="natural earth",
    title="Global Earthquake Activity",
)
fig.show()
