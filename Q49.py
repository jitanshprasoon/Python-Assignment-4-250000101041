# Q49: Create and use a student marks calculation module
from pathlib import Path
import importlib.util
import sys

source = """def calculate_total(marks):
    return sum(marks)

def calculate_average(marks):
    if not marks:
        raise ValueError("No marks provided")
    return sum(marks) / len(marks)
"""
path = Path("student_marks.py")
path.write_text(source, encoding="utf-8")
spec = importlib.util.spec_from_file_location("student_marks", path)
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)
marks = [float(x) for x in input("Enter subject marks separated by spaces: ").split()]
if marks:
    print("Total:", module.calculate_total(marks))
    print("Average:", module.calculate_average(marks))
else:
    print("No marks entered.")
print("Module created at:", path.resolve())
