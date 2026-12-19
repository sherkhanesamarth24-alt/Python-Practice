
def find_duplicates(arr):

    seen = set()
    duplicates = []

    for num in arr:

        if num in seen:
            if num not in duplicates:
                duplicates.append(num)

        else:
            seen.add(num)

    return duplicates


numbers = [10, 20, 30, 20, 40, 10, 50, 30, 60]

result = find_duplicates(numbers)

print("Original Array:", numbers)
print("Duplicate Elements:", result)

