# Q32: Demonstrate variable-length arguments using *args
def add_all(*args):
    return sum(args)
print("Sum:", add_all(2, 4, 6, 8))
print("Another sum:", add_all(1, 3, 5))
