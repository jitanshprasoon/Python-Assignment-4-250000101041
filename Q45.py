# Q45: Demonstrate from module import *
from math import *
n = float(input("Enter a non-negative number: "))
if n >= 0:
    print("Square root:", sqrt(n))
    print("Ceiling:", ceil(n))
    print("Floor:", floor(n))
else:
    print("Enter a non-negative number.")
