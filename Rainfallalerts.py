
import csv

data = [
    ["Kaski", "2026-07-10", 145.5],
    ["Kathmandu", "2026-07-10", 32.0],
    ["Sunsari", "2026-07-10", 88.4],
    ["Jumla", "2026-07-10", 4.2],
    ["Chitwan", "2026-07-10", 66.0]
]

with open("rainfall.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["district", "date", "rain_mm"])
    writer.writerows(data)


alerts = 0

with open("rainfall.csv", "r", newline="") as infile:
    reader = csv.DictReader(infile)

    with open("rain_alerts.csv", "w", newline="") as outfile:

        new_fields = reader.fieldnames + ["alert"]

        writer = csv.DictWriter(
            outfile,
            fieldnames=new_fields
        )

        writer.writeheader()

        for row in reader:

            rain = float(row["rain_mm"])

            if rain >= 100:
                row["alert"] = "RED"

            elif rain >= 64.5:
                row["alert"] = "ORANGE"

            else:
                continue

            writer.writerow(row)
            alerts += 1


with open("rain_alerts.csv", "r") as file:
    print(file.read())

print("Districts with an alert:", alerts)
