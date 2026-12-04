import plotly.express as px
from die import Die

# Create a D6.
die = Die()

# Make some rolls, and store the results in a list.
results = []
for _ in range(1_000):
    result = die.roll()
    results.append(result)

# Analyze the results.
frequencies = []
possible_results = range(1, die.num_sides + 1)
for value in possible_results:
    frequency = results.count(value)
    frequencies.append(frequency)

# Visualize the results.
fig = px.bar(x=possible_results, y=frequencies, template="seaborn")
fig.update_layout(
    title="Results of Rolling One D6 1,000 Times",
    xaxis_title="Result",
    yaxis_title="Frequency of Result",
)

fig.show()
