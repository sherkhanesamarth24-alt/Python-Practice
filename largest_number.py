
def find_largest(arr):
    largest = arr[0]

    for num in arr:
        if num > largest:
            largest = num

    return largest


numbers = [15, 85, 32, 99, 45, 10]

result = find_largest(numbers)

print("Numbers:", numbers)
print("Largest Number:", result)

