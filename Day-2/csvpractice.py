import csv

data = [
    ["Name", "Age", "Id"],
    ["Sreyas", 20, "17217"]]

#newline tells python to not handle the line breaks
with open("prac.csv", "w", newline="") as file:
    writer = csv.writer(file)
    for row in data:
        writer.writerow(row)

# to write in a new file
with open("prac.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

# if we want to access only a particular column, we can use 0-based indexing to select as such
with open("prac.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row[0])

# we can also read, csv as a dictionary

with open("prac.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row)