grades = {
    "Aarav": 85,
    "Diya": 92,
    "Kabir": 78,
    "Ananya": 95,
    "Rohan": 88
}
total = 0
for score in grades.values():
    total += score

average = total / len(grades)
highest_student = max(grades, key=grades.get)
lowest_student = min(grades, key=grades.get)

print("===== Student Grade Book =====")
print("Class Average:", average)
print("Highest Scorer:", highest_student, "-", grades[highest_student])
print("Lowest Scorer:", lowest_student, "-", grades[lowest_student])
name = input("Enter a student's name: ")
score = grades.get(name)
if score is not None:
    print(name, "scored", score)
else:
    print("Student not found.")