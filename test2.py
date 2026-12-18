students = [
    {"id": 101, "name": "Aarav", "marks": 88},
    {"id": 102, "name": "Diya", "marks": 92},
    {"id": 103, "name": "Rohan", "marks": 76},
    {"id": 104, "name": "Ananya", "marks": 85},
    {"id": 102, "name": "Diya Sharma", "marks": 94},  # Duplicate ID 102
    {"id": 105, "name": "Kabir", "marks": 69},
    {"id": 106, "name": "Meera", "marks": 91},
    {"id": 107, "name": "Vikram", "marks": 81},
    {"id": 105, "name": "Kabir Verma", "marks": 73},  # Duplicate ID 105
    {"id": 108, "name": "Sneha", "marks": 95},
]
merged = {}
for student in students:
    stu_id = student["id"]
    if stu_id not in merged:
        merged[stu_id] = {
            "id": stu_id,
            "name":student["name"],
            "marks":[student["marks"]]
        }
    else:
        merged[stu_id]["marks"].append(student["marks"])

result = list(merged.values())
print(result)