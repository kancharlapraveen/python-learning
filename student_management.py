students = ["Praveen", "Sai" ,"Siva"]

print("STUDENT NAMES:")
print(students)

students.append("Ravi")
print("After adding:", students)
students.append("Pandu")
print("After adding:",students)

subjects = ("Python", "java", "SQL", "Machine Learning")

print("\nSUBJECTS")
print(subjects)
print("First subject:",subjects[0])
print()

student ={
    "name": "Praveen",
    "age": 21,
    "branch": "IoT",
    "marks": 85
}

print("\nSTUDENT DETAILS:")
print(student)

student["marks"]= 90
student["city"] = "guntur"

print("Updated details:", student)
student["marks"]= 95
print("Updated details:", student)

skills = {"python","java","SQL"}
print("\nSTUDENT SKILLS:")
print(skills)

skills.add("Machine Learning")
print("Updated Skills:", skills)
skills.add("C++")
print("Updated Slills:", skills)

name = "Praveen"
print("\nSTRING OPERATIONS:")
print("Name:",name)
print("Uppercase:",name.upper())
print("Lowercase:",name.lower())
print("Name Length",len(name))
print("First Three Letters:",name[0:3])
print("last three letters:",name[-31:])

print("\nStudent Management System Completed!")