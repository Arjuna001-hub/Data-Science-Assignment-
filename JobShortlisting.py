required = {"python", "sql", "excel", "statistics"}

applicants = [
    {"name": "Ram", "age": 24, "cgpa": 3.4,
     "skills": {"python", "excel", "html"}},

    {"name": "Sita", "age": 37, "cgpa": 3.8,
     "skills": {"python", "sql", "excel", "statistics"}},

    {"name": "Gita", "age": 26, "cgpa": 3.6,
     "skills": {"python", "sql", "statistics", "tableau"}},

    {"name": "Hari", "age": 29, "cgpa": 2.7,
     "skills": {"sql", "excel", "statistics", "python"}}
]

shortlisted = []
extra_skills = set()

for applicant in applicants:

    name = applicant["name"]
    age = applicant["age"]
    cgpa = applicant["cgpa"]
    skills = applicant["skills"]

    extra_skills.update(skills - required)

    if age < 21 or age > 35:
        print(f"{name}: rejected (age {age})")
        continue

    matched = skills & required
    missing = required - skills

    percentage = len(matched) / len(required) * 100

    if percentage >= 75 and cgpa >= 2.5:

        print(
            f"{name}: {percentage:.0f}% match, "
            f"shortlisted, missing {sorted(missing)}"
        )

        shortlisted.append((name, percentage, cgpa))

    else:

        print(
            f"{name}: {percentage:.0f}% match, "
            f"not shortlisted, missing {sorted(missing)}"
        )

shortlisted.sort(key=lambda x: (-x[1], -x[2]))

interview_order = [x[0] for x in shortlisted]

print("Interview order:", interview_order)
print("Extra skills seen (not required):", sorted(extra_skills))