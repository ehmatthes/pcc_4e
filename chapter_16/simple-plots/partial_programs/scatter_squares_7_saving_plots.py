from pathlib import Path
import matplotlib.pyplot as plt

x_values = range(1, 1001)
y_values = [x**2 for x in x_values]

plt.style.use("seaborn-v0_8-darkgrid")
fig, ax = plt.subplots(figsize=(1500, 900, "px"))
ax.scatter(x_values, y_values, c=y_values, cmap="Greens", s=10)

# Set chart title and axis labels.
ax.set_title("Square Numbers", fontsize=24)
ax.set_xlabel("Value", fontsize=14)
ax.set_ylabel("Square of Value", fontsize=14)

# Set size of tick labels.
ax.tick_params(labelsize=14)

# Format each axis.
ax.set_xlim(0, 1100)
ax.set_ylim(0, 1_100_000)
ax.ticklabel_format(style="plain", axis="y")

path = Path(__file__).parent / "squares_plot.png"
fig.savefig(path)
