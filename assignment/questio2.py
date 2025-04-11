import matplotlib.pyplot as plt

# X-axis values (0 to 11 for 12 months)
x = range(12)

# Y-axis values
y1 = [1, 2, 4, 3, 2, 4, 3, 3, 2, 2, 1, 4]
y2 = [2, 3, 4, 4, 5, 4, 3, 3, 4, 3, 2, 6]

# Create figure and axis
fig, ax = plt.subplots()

# Set yticks dynamically
ax.set_yticks(range(1, max(y2) + 2))  # Ensuring all y-values fit

# Set x-ticks and labels
str_month_list = ['January', 'February', 'March', 'April', 'May', 'June', 
                  'July', 'August', 'September', 'October', 'November', 'December']
ax.set_xticks(x)
ax.set_xticklabels(str_month_list, rotation=90, fontsize='small')

# Set title and labels
ax.set_title('Profit')
ax.set_xlabel('Months')
ax.set_ylabel('Income in Lakhs')

# Plot the data
ax.plot(x, y1, color='g', linestyle='dashed', marker='D', label='Projected Profit')
ax.plot(x, y2, color='r', linestyle='dashdot', marker='o', label='Actual Profit')

# Adding legend
ax.legend(loc='best')

# Show plot
plt.show()
