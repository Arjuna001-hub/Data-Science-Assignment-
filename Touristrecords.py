
import csv

tourists = [
    {"name": "Emma", "country": "UK", "nights": 4, "spend_usd": 800},
    {"name": "Yuki", "country": "Japan", "nights": 6, "spend_usd": 1200},
    {"name": "Liam", "country": "USA", "nights": 3, "spend_usd": 650}
]

fields = ["name", "country", "nights", "spend_usd"]

with open("tourists.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields)

    writer.writeheader()
    writer.writerows(tourists)

new_tourist = {
    "name": "Priya",
    "country": "India",
    "nights": 2,
    "spend_usd": 300
}

with open("tourists.csv", "a", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields)

    writer.writerow(new_tourist)

total_spend = 0
rows = 0

with open("tourists.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(",".join(row.values()))

        total_spend += int(row["spend_usd"])
        rows += 1

print("Rows (without header):", rows)
print("Total spend: USD", total_spend)
