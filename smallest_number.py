
def find_smallest(arr):
    smallest = arr[0]

    for num in arr:
        if num < smallest:
            smallest = num

    return smallest


numbers = [45, 12, 78, 5, 34, 9]

result = find_smallest(numbers)

print("Numbers:", numbers)
print("Smallest Number:", result)

