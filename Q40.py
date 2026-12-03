# Q40: Same local variable name in two different functions
def first():
    message = "Local to first function"
    print(message)
def second():
    message = "Local to second function"
    print(message)
first()
second()
