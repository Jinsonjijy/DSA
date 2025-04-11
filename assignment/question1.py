import matplotlib.pyplot as plt

# x-axis values
x = [1, 2, 3, 4, 5]

# Y-axis values
y1 = [2, 3, 4, 5, 6]
y2 = [1, 4, 9, 16, 25]

# Create figure and axis
fig, ax = plt.subplots()

# Set ticks
ax.set_yticks(range(0, 26))
ax.set_xticks(range(0, 6))

# Set title and labels
ax.set_title('My first matplotlib plot')
ax.set_xlabel('Values')
ax.set_ylabel('Value+1, Squares')

# Plot the data
ax.plot(x, y1, color='g', linestyle='dashed', marker='o', label='Values + 1')
ax.plot(x, y2, color='r', linestyle='dashed', marker='o', label='Squares')

# Adding legend
ax.legend(loc='best')

# Show plot
plt.show()
