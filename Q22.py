# Q22: Function to find largest element in a list
def largest(values):
    if not values:
        raise ValueError("Empty list")
    return max(values)
nums = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
try:
    print("Largest:", largest(nums))
except ValueError as e:
    print(e)
