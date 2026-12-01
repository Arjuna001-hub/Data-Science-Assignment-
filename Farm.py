with open("farm_log.txt", "w", encoding="utf-8") as file:

    file.write("2026-11-01,Rice,Watering,2\n")
    file.write("2026-11-01,Wheat,Weeding,3\n")
    file.write("2026-11-02,Rice,Fertilizer,1\n")
    file.write("2026-11-03,Wheat,Harvest,4\n")


with open("farm_log.txt", "a", encoding="utf-8") as file:

    file.write("2026-11-04,Rice,Harvest,5\n")


hours_per_crop = {}
harvest_days = []

with open("farm_log.txt", "r", encoding="utf-8") as file:

    for line in file:

        data = line.strip().split(",")

        date = data[0]
        crop = data[1]
        activity = data[2]
        hours = int(data[3])
        

        if crop in hours_per_crop:
            hours_per_crop[crop] += hours
        else:
            hours_per_crop[crop] = hours


        if activity == "Harvest":
            harvest_days.append(date + " " + crop)
            

with open("farm_log.txt", "r", encoding="utf-8") as file:

    entries = file.readlines()
    total_entries = len(entries)
    

print("\n MY AGRI FARM REPORT")

print("Crops: Rice and Wheat")

print("Hours per crop:", hours_per_crop)

print("Harvest days:", harvest_days)

print("Entries in log:", total_entries)

print("=========================================")
