# Q43: Import math and calculate square root and factorial
import math
n = int(input("Enter a non-negative integer: "))
if n < 0:
    print("Enter a non-negative integer.")
else:
    print("Square root:", math.sqrt(n))
    print("Factorial:", math.factorial(n))
