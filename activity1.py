def square_and_filter(start, end):
    numbers = list(range(start, end + 1))
    squares = [num ** 2 for num in numbers]
    even_squares = [sq for sq in squares if sq % 2 == 0]
    odd_squares = [sq for sq in squares if sq % 2 != 0]
    return even_squares, odd_squares
start = int(input("Enter the beginning of the range: "))
end = int(input("Enter the end of the range: "))
even, odd = square_and_filter(start, end)
print("Even squares:", even)
print("Odd squares:", odd)