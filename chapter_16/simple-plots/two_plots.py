import matplotlib.pyplot as plt

x_values = range(1, 101)
squares = [x**2 for x in x_values]
doubled_squares = [2*square for square in squares]

# Create a figure with one row of two plots.
fig, axs = plt.subplots(nrows=1, ncols=2, sharey=True, layout="constrained")

# Build the first plot.
axs[0].plot(x_values, squares)
axs[0].set_title("Squares")

# Build the second plot.
axs[1].plot(x_values, doubled_squares)
axs[1].set_title("Doubled Squares")

plt.show()
