# Q42: Create and import a module containing arithmetic functions
from pathlib import Path
import importlib.util
import sys

source = """def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b
"""
path = Path("arithmetic_module.py")
path.write_text(source, encoding="utf-8")
spec = importlib.util.spec_from_file_location("arithmetic_module", path)
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)
x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
print("Addition:", module.add(x, y))
print("Subtraction:", module.subtract(x, y))
print("Multiplication:", module.multiply(x, y))
try:
    print("Division:", module.divide(x, y))
except ZeroDivisionError as e:
    print(e)
print("Module created at:", path.resolve())
