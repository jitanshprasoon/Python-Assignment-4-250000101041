# Q14: Function to find square and cube
def square_cube(n):
    return n ** 2, n ** 3
n = float(input("Enter a number: "))
square, cube = square_cube(n)
print("Square:", square)
print("Cube:", cube)
