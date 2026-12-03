# Q44: Import a specific function from a module
from math import sqrt
n = float(input("Enter a non-negative number: "))
if n >= 0:
    print("Square root:", sqrt(n))
else:
    print("No real square root for a negative number.")
