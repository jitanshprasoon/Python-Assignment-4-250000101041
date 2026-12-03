# Q23: Function to calculate average of a list
def average(values):
    if not values:
        raise ValueError("Empty list")
    return sum(values) / len(values)
nums = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
try:
    print("Average:", average(nums))
except ValueError as e:
    print(e)
