# Q21: Function to calculate sum of digits
def digit_sum(n):
    return sum(int(ch) for ch in str(abs(n)))
n = int(input("Enter an integer: "))
print("Sum of digits:", digit_sum(n))
