# Q47: Generate five random integers
import random
low = int(input("Enter lower limit: "))
high = int(input("Enter upper limit: "))
if low <= high:
    for i in range(5):
        print("Random integer", i + 1, ":", random.randint(low, high))
else:
    print("Lower limit must not exceed upper limit.")
