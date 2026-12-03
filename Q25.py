# Q25: Function to find string length without len()
def string_length(text):
    count = 0
    for _ in text:
        count += 1
    return count
s = input("Enter a string: ")
print("Length:", string_length(s))
