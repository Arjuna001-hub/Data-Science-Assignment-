
import csv
menu = [
    ["Momo, Buff", 180, "Snacks"],
    ["Thakali Set", 450, "Meal"],
    ["Lassi", 120, "Drink"],
    ["Chowmein", 150, "Snacks"]
]

header = ["item", "price", "category"]
with open("menu.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(header)
    writer.writerows(menu)

# Read file as plain text
with open("menu.csv", "r") as file:
    print(file.read())
    