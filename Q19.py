# Q19: Function to check palindrome string
def is_palindrome(text):
    cleaned = "".join(ch.casefold() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]
s = input("Enter a string: ")
print("Palindrome" if is_palindrome(s) else "Not a palindrome")
