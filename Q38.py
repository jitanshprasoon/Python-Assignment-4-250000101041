# Q38: Local and global variables with the same name
value = "Global value"
def show():
    value = "Local value"
    print("Inside function:", value)
show()
print("Outside function:", value)
