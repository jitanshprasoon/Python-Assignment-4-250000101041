# Q37: Demonstrate global variable inside a function
message = "This is a global variable."
def display():
    print("Inside function:", message)
display()
print("Outside function:", message)
