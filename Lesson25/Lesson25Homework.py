books = [
    "Harry Potter",
    "The Hobbit",
    "Percy Jackson",
    "The Hunger Games",
    "Diary of a Wimpy Kid"
]
copies = [3, 0, 5, 2, 0]

library = {book: copy for book, copy in zip(books, copies)}
print("===== Library Books =====")
print(library)

available_books = [book for book, copy in library.items() if copy > 0]
print("\nAvailable books:")
for book in available_books:
    print(book)

late_fees = [10, 20, 15, 25, 30]
updated_fees = list(map(lambda fee: fee + 5, late_fees))
print("\nUpdated late fees:")
print(updated_fees)
chosen_book = input("\nEnter the book you want: ")
if chosen_book not in library or library[chosen_book] == 0:
    print("Sorry, that book is unavailable.")
    exit()

print("Good news! The book is available.")
print("Copies available:", library[chosen_book])