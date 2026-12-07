
import csv
data = [
    ["Sandip", 78, 65, 82],
    ["Santosh", 92, 88, 74],
    ["Arjun", 45, 30, 61],
    ["chand", 67, 72, 90]
]

header = ["name", "python", "stats", "english"]

with open("marks.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(header)
    writer.writerows(data)

def get_grade(mark):

    if mark >= 90:
        return "A+"
    elif mark >= 80:
        return "A"
    elif mark >= 70:
        return "B+"
    elif mark >= 60:
        return "B"
    elif mark >= 50:
        return "C+"
    elif mark >= 40:
        return "C"
    elif mark >= 35:
        return "D"
    else:
        return "NG"


passed = 0
total_students = 0

with open("marks.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:

        total_students += 1

        python = int(row["python"])
        stats = int(row["stats"])
        english = int(row["english"])

        marks = [python, stats, english]
        grades = [get_grade(mark) for mark in marks]
        if "NG" in grades:
            result = "Not Graded"
        else:
            result = "Pass"
            passed += 1

        print(row["name"], marks, grades, result)

print("Students passed:", passed, "of", total_students)
