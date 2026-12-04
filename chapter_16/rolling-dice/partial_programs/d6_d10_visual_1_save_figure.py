from pathlib import Path
import plotly.express as px
from die import Die

# Create a D6 and a D10.
die_1 = Die()
die_2 = Die(10)

# Make some rolls, and store the results in a list.
results = []
for _ in range(50_000):
    result = die_1.roll() + die_2.roll()
    results.append(result)

# Analyze the results.
frequencies = []
max_result = die_1.num_sides + die_2.num_sides
possible_results = range(2, max_result + 1)
for value in possible_results:
    frequency = results.count(value)
    frequencies.append(frequency)

# Visualize the results.
fig = px.bar(x=possible_results, y=frequencies, template="seaborn")
fig.update_layout(
    title="Results of Rolling a D6 and a D10 50,000 Times",
    xaxis_title="Result",
    yaxis_title="Frequency of Result",
    xaxis_dtick=1,
)

path = Path(__file__).parent / "d6_d10.html"
fig.write_html(path)
