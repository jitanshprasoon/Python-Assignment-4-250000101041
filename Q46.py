# Q46: Import a module using an alias
import math as m
n = float(input("Enter a non-negative number: "))
if n >= 0:
    print("Square root:", m.sqrt(n))
    print("Factorial of integer part:", m.factorial(int(n)))
else:
    print("Enter a non-negative number.")
