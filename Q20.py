# Q20: Function to reverse a string
def reverse_string(text):
    result = ""
    for ch in text:
        result = ch + result
    return result
s = input("Enter a string: ")
print("Reversed:", reverse_string(s))
