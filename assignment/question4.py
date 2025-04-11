import csv

# Opening the CSV file
with open('Result.csv', mode='r') as file:
    # Reading the CSV file
    csvFile = csv.reader(file)
    
    # Displaying the contents of the CSV file
    for lines in csvFile:
        print(lines)
