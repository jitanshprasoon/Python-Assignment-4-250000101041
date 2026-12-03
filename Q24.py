# Q24: Function to count vowels
def count_vowels(text):
    return sum(1 for ch in text if ch.lower() in "aeiou")
s = input("Enter a string: ")
print("Vowels:", count_vowels(s))
