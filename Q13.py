# Q13: Function to calculate circle area
import math
def circle_area(radius):
    return math.pi * radius ** 2
r = float(input("Enter radius: "))
if r >= 0:
    print("Area:", circle_area(r))
else:
    print("Radius cannot be negative.")
