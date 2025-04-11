import csv
# field names
fields = ['Name', 'Branch', 'Year', 'CGPA']
# data rows of csv file
rows = [ ['Nikhil K', 'CSE', '2', '9.0'],
         ['Arun Babu', 'CSE', '2', '9.1'],
         ['Adithya P', 'IT', '2', '9.3'],
         ['Sagar A J', 'ME', '1', '9.5'],
         ['Pradeep P', 'CE', '3', '7.8'],
         ['Sahil M', 'ECE', '2', '9.1']]

# name of csv file
filename = "Result.csv"

# writing to csv file
with open(filename, 'w', newline='') as csvfile:
    # creating a csv writer object
    csvwriter = csv.writer(csvfile)

    # writing the fields
    csvwriter.writerow(fields)

    # writing the data rows
    csvwriter.writerows(rows)
