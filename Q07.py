# Q07: Factorial using math module
import math
n = int(input("Enter a non-negative integer: "))
if n >= 0:
    print("Factorial:", math.factorial(n))
else:
    print("Factorial is not defined for negative integers.")
