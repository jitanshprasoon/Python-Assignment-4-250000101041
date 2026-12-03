# Q06: Square root using math module
import math
n = float(input("Enter a non-negative number: "))
if n >= 0:
    print("Square root:", math.sqrt(n))
else:
    print("A negative number has no real square root.")
