# Q18: Function to check prime number
def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True
n = int(input("Enter an integer: "))
print("Prime" if is_prime(n) else "Not prime")
