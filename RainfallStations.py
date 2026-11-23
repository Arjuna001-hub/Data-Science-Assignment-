rain = {
    "Kathmandu": [0, 12.5, 70.2, 118.0, 40.1, 0, 1.2],
    "Pokhara": [35.0, 88.4, 20.3, 95.0, 5.0, 0, 0],
    "Biratnagar": [0, 0, 2.0, 10.5, 66.0, 210.5, 130.0]
}

heavy_stations = set()
totals = {}

for station, days in rain.items():

    total = sum(days)
    rainy_days = 0
    peak = max(days)
    peak_day = days.index(peak) + 1

    streak = 0
    flood = False

    for amount in days:

        if amount > 0:
            rainy_days += 1

        if amount >= 64.5:
            heavy_stations.add(station)
            streak += 1

            if streak >= 2:
                flood = True

        else:
            streak = 0

    totals[station] = total

    if flood:
        status = "FLOOD WATCH"
    else:
        status = "normal"

    print(
        f"{station:<12} total {total:6.1f} mm, "
        f"rainy days {rainy_days}, peak {peak} mm "
        f"on day {peak_day}, {status}"
    )

wettest = max(totals, key=totals.get)

print("Wettest station:", wettest)
print("Stations with heavy rain:", sorted(heavy_stations))