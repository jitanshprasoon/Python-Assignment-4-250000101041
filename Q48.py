# Q48: Calculate a mathematical expression using math module
# Expression: sqrt(x^2 + y^2) + sin(angle in degrees)
import math
x = float(input("Enter x: "))
y = float(input("Enter y: "))
angle = float(input("Enter angle in degrees: "))
result = math.sqrt(x ** 2 + y ** 2) + math.sin(math.radians(angle))
print("Result:", result)
