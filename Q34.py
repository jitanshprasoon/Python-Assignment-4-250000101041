# Q34: Function returns uppercase and lowercase character counts
def count_case(text):
    upper = sum(1 for ch in text if ch.isupper())
    lower = sum(1 for ch in text if ch.islower())
    return upper, lower
s = input("Enter a string: ")
upper, lower = count_case(s)
print("Uppercase:", upper)
print("Lowercase:", lower)
