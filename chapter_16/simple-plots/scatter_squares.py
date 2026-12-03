from pathlib import Path
import matplotlib.pyplot as plt

x_values = range(1, 1001)
y_values = [x**2 for x in x_values]

plt.style.use("seaborn-v0_8-darkgrid")
path_style = Path(__file__).parent / "my_style.mplstyle"
plt.style.use(path_style)

fig, ax = plt.subplots()
ax.scatter(x_values, y_values, s=10)

# Set chart title and axis labels.
ax.set_title("Square Numbers")
ax.set_xlabel("Value")
ax.set_ylabel("Square of Value")

# Format each axis.
ax.set_xlim(0, 1100)
ax.set_ylim(0, 1_100_000)

plt.show()
