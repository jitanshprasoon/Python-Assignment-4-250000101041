# Q17: Function to calculate factorial
def factorial(n):
    if n < 0:
        raise ValueError("Negative factorial is undefined.")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
n = int(input("Enter a non-negative integer: "))
try:
    print("Factorial:", factorial(n))
except ValueError as e:
    print(e)
