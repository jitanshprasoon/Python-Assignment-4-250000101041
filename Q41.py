# Q41: Create and import a user-defined square module
from pathlib import Path
import importlib.util
import sys

module_path = Path("square_module.py")
module_path.write_text("def square(number):\n    return number ** 2\n", encoding="utf-8")
spec = importlib.util.spec_from_file_location("square_module", module_path)
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)
n = float(input("Enter a number: "))
print("Square:", module.square(n))
print("Module created at:", module_path.resolve())
