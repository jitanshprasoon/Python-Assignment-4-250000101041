# Q10: ceil(), floor() and sqrt()
import math
n = float(input("Enter a non-negative number: "))
print("Ceiling:", math.ceil(n))
print("Floor:", math.floor(n))
if n >= 0:
    print("Square root:", math.sqrt(n))
else:
    print("No real square root for a negative number.")
