
habit = ("Reading", "Every day", "30 minutes")

weekly_record = (True, True, False, True, True, False, True)

print("Habit:", habit[0])
print("Frequency:", habit[1])
print("Goal:", habit[2])

print("Number of habit details:", len(habit))
print("Number of days recorded:", len(weekly_record))

print("First day:", weekly_record[0])
print("Fourth day:", weekly_record[3])

print("First three days:", weekly_record[:3])
print("Last three days:", weekly_record[-3:])


new_habit = habit + ("Important",)
print("New habit tuple:", new_habit)