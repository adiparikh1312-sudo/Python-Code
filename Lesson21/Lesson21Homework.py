def square_numbers(start, end):
    squares = []

    for i in range(start, end + 1):
        squares.append(i ** 2)

    even_squares = []
    odd_squares = []

    for num in squares:
        if num % 2 == 0:
            even_squares.append(num)
        else:
            odd_squares.append(num)

    print("Square Values:", squares)
    print("Even Square Values:", even_squares)
    print("Odd Square Values:", odd_squares)


# Input
start = int(input("Enter the beginning range: "))
end = int(input("Enter the ending range: "))

square_numbers(start, end)