# Q50: Create a package with two modules and import functions from both
from pathlib import Path
import importlib

package = Path("student_package")
package.mkdir(exist_ok=True)
(package / "__init__.py").write_text("# Student package\n", encoding="utf-8")
(package / "addition.py").write_text(
    "def add(a, b):\n    return a + b\n", encoding="utf-8"
)
(package / "multiplication.py").write_text(
    "def multiply(a, b):\n    return a * b\n", encoding="utf-8"
)

importlib.invalidate_caches()
from student_package.addition import add
from student_package.multiplication import multiply

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
print("Addition:", add(x, y))
print("Multiplication:", multiply(x, y))
print("Package created at:", package.resolve())
