
import csv

total = 0
items = []

with open("menu.csv", "r", newline="") as file:
    reader = csv.reader(file)
    header = next(reader)
    print("Header:", header)

    for row in reader:
        price = int(row[1])

        print(row, "->", type(row[1]).__name__,
              "converted to", price)
        total += price
        items.append([row[0], price])
expensive = max(items, key=lambda x: x[1])

print("Total of all items: Rs", total)
print("Most expensive:", expensive[0], expensive[1])
