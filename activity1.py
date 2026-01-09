def square_and_filter(start, end):
    numbers = []
    for i in range(start, end + 1):
        numbers.append(i)
    squares = []
    for num in numbers:
        square = 0
        for _ in range(num):
            square += num
        squares.append(square)
    even_squares = []
    odd_squares = []
    for square in squares:
        if square % 2 == 0:
            even_squares.append(square)
        else:
            odd_squares.append(square)
        print("Even squares:", even_squares)
    print("Odd squares:", odd_squares)
square_and_filter(1, 5)