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
print(total)
highest = max(marks.values())
print(highest)
lowest = min(marks.values())
print(lowest)
