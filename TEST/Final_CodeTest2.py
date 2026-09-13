students = {
    "Aditya": [92, 88, 95, 90, 85],
    "Aryan": [78, 82, 75, 88, 80],
    "Shiva": [95, 91, 89, 94, 96],
    "Rahul": [65, 72, 68, 75, 70],
    "Kabir": [45, 52, 48, 55, 50]
}

top_student = ""
top_average = 0

for name, grades in students.items():

    average = sum(grades) / len(grades)

    print("Student:", name)
    print("Grades:", grades)
    print("Average:", round(average, 2))

    if average >= 50:
        print("Status: PASS")
    else:
        print("Status: FAIL")

    print("----------------")

    if average > top_average:
        top_average = average
        top_student = name

print("TOP STUDENT:", top_student)
print("TOP AVERAGE:", round(top_average, 2))