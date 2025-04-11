import csv
import matplotlib.pyplot as plt

# Step 1: Create the CSV file
csv_filename = "myClass.csv"

data = [
    ["Name", "Branch", "Year", "CGPA"],
    ["Nikhil K", "CSE", 2, 9.5],
    ["Anish B", "CSE", 3, 7.8],
    ["Adithaya P", "IT", 4, 8.8],
    ["Sagar A J", "ME", 2, 9.7],
    ["Pradeep P", "ECE", 3, 8.9],
    ["Sahil M", "EE", 2, 7.9],
    ["Manu K P", "EI", 4, 9.9],
    ["Karun S", "CSE", 2, 8.5]
]

# Writing to CSV file
with open(csv_filename, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)

print(f"CSV file '{csv_filename}' created successfully.")

# Step 2: Read the CSV file and extract Name and CGPA columns
names = []
cgpas = []

with open(csv_filename, mode="r") as file:
    reader = csv.reader(file)
    next(reader)  # Skip header row
    for row in reader:
        names.append(row[0])  # Name column
        cgpas.append(float(row[3]))  # CGPA column (convert to float)

# Step 3: Plot the CGPA as a bar graph
plt.figure(figsize=(10, 5))
plt.bar(names, cgpas, color="skyblue", edgecolor="black")

plt.xlabel("Students")
plt.ylabel("CGPA")
plt.title("Student CGPA")
plt.xticks(rotation=45)  # Rotate names for better visibility

plt.show()
