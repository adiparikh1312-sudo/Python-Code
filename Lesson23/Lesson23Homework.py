students = {
    "S101": {"Name": "Alice", "Subject": "Math"},
    "S102": {"Name": "Bob", "Subject": "Science"},
    "S103": {"Name": "Charlie", "Subject": "English"}
}

print(students.get("S101"))
print(students.get("S200", "Record not found"))


students["S104"] = {
    "Name": "David",
    "Subject": "History"
}


students["S102"]["Subject"] = "Computer Science"


students.pop("S103")


print("Number of records:", len(students))


print("\nFinal Student Records:")
for student_id, details in students.items():
    print(student_id, ":", details)