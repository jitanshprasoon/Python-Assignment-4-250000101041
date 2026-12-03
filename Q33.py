# Q33: Function accepts a list and returns its largest element
def find_largest(values):
    if not values:
        raise ValueError("Empty list")
    return max(values)
nums = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
try:
    print("Largest:", find_largest(nums))
except ValueError as e:
    print(e)
