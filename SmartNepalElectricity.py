meters = {
    "H-101": [1200, 1265, 1340, 1520, 1590],
    "H-102": [880, 910, 945, 975, 1010],
    "H-103": [2300, 2420, 2470, 2530, 2700]
}

slabs = [
    (20, 4),
    (30, 7),
    (50, 9),
    (float("inf"), 11)
]

total_revenue = 0
spikes = []

for house, readings in meters.items():

    monthly_units = []

    # Calculate monthly consumption
    for i in range(1, len(readings)):

        units = readings[i] - readings[i - 1]
        monthly_units.append(units)

    average = sum(monthly_units) / len(monthly_units)

    # Calculate latest month's bill
    remaining = monthly_units[-1]
    bill = 0

    for limit, rate in slabs:

        if remaining <= 0:
            break

        units = min(remaining, limit)

        bill += units * rate
        remaining -= units

    total_revenue += bill

    print(
        f"{house}: monthly units {monthly_units}, "
        f"avg {average:.1f}, latest bill Rs {bill}"
    )

    # Detect consumption spikes
    for i in range(1, len(monthly_units)):

        previous = monthly_units[i - 1]
        current = monthly_units[i]

        if current > previous * 1.5:

            spikes.append(
                (house, i + 1, previous, current)
            )

print("Spikes (>50% jump):")

for house, month, previous, current in spikes:

    print(
        f"  {house} month {month}: "
        f"{previous} -> {current} units"
    )

print("Total latest-month revenue: Rs", total_revenue)