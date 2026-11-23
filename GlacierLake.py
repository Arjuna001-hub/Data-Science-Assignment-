lakes = {
    "Tsho Rolpa": (
        20.0, 24.0,
        [17.2, 17.5, 18.3, 19.0, 20.1, 22.0, 24.4, 25.0]
    ),

    "Imja": (
        15.0, 18.0,
        [12.0, 12.1, 12.3, 12.2, 12.6, 13.0, 13.1, 13.3]
    ),

    "Thulagi": (
        30.0, 33.0,
        [28.0, 28.9, 29.5, 30.2, 30.4, 30.1, 29.8, 29.6]
    )
}

status_groups = {
    "Normal": [],
    "Watch": [],
    "Danger": []
}

for lake, data in lakes.items():

    warning, danger, readings = data

    rises = []

    for i in range(1, len(readings)):
        rise = readings[i] - readings[i - 1]
        rises.append(round(rise, 2))

    max_rise = max(rises)

    rapid_count = 0
    rapid = False

    for rise in rises:

        if rise > 0.5:
            rapid_count += 1

            if rapid_count >= 3:
                rapid = True
        else:
            rapid_count = 0

    status = "Normal"
    hour = None

    for i, level in enumerate(readings):

        if level >= danger:
            status = "Danger"
            hour = i
            break

        elif level >= warning and status == "Normal":
            status = "Watch"
            hour = i

    status_groups[status].append(lake)

    message = status

    if status != "Normal":
        message += f" (from hour {hour})"

    if rapid:
        message += " + RAPID RISE"

    print(
        f"{lake:<10} max {max(readings):.1f} m, "
        f"biggest rise {max_rise:.1f} m, status {message}"
    )

print(status_groups)

for lake in status_groups["Danger"]:
    print("EVACUATE downstream of:", lake)