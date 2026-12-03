# Q16: Function to find greatest among three numbers
def greatest(a, b, c):
    return max(a, b, c)
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))
print("Greatest:", greatest(a, b, c))
