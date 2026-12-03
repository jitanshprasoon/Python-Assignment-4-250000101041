# Q39: Modify global variable using global keyword
counter = 10
def update():
    global counter
    counter += 5
print("Before:", counter)
update()
print("After:", counter)
