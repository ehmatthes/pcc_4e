import matplotlib.pyplot as plt
from random_walk import RandomWalk

# Make a random walk.
rw = RandomWalk()
rw.fill_walk()

# Plot the points in the walk.
plt.style.use("classic")
fig, ax = plt.subplots(figsize=(1200, 1200, "px"))

point_numbers = range(rw.num_points)
ax.scatter(rw.x_values, rw.y_values, c=point_numbers, cmap="Blues",
    edgecolors="none", s=15)
ax.set_aspect("equal")

plt.show()
