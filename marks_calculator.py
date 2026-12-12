subjects = ["python","Java","SQL","Maths","English"]
print(subjects)
marks ={
    "Python":90,
    "Java":85,
    "SQL":80,
    "Maths":95,
    "English": 75,
}
total = sum(marks.values())
print(total)
average = total / len(marks)
print(average)
highest = max(marks.values())
print(highest)
lowest = min(marks.values())
print(lowest)

if average >= 90:
    print("Grade: A")

elif average >= 80:
    print("Grade: B")

elif average >= 70:
    print("Grade: C")

elif average >= 60:
    print("Grade: D")

else:
    print("Grade: Fail")