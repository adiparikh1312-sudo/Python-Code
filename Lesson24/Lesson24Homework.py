from array import array

snack_box1 = {"Chips", "Cookies", "Juice", "Sandwich"}
snack_box2 = {"Juice", "Apple", "Cookies", "Muffin"}

print("Snack Box 1:", snack_box1)
print("Snack Box 2:", snack_box2)

snack_box1.add("Banana")
print("\nSnack Box 1 after adding Banana:", snack_box1)

common_snacks = snack_box1.intersection(snack_box2)
print("Common snacks:", common_snacks)

snack_counts = array('i', [15, 20, 10, 25])

print("\nOriginal snack counts:", snack_counts)

snack_counts.insert(2, 18)
snack_counts.append(30)

print("Updated snack counts:", snack_counts)

count_20 = snack_counts.count(20)
print("Number of times 20 appears:", count_20)

snack_counts.reverse()
print("Reversed snack counts:", snack_counts)