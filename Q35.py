# Q35: Function returns both sum and product
def sum_product(a, b):
    return a + b, a * b
x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
total, product = sum_product(x, y)
print("Sum:", total)
print("Product:", product)
