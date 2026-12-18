
def find_missing_number(arr, n):

    expected_sum = n * (n + 1) // 2

    actual_sum = sum(arr)

    missing = expected_sum - actual_sum

    return missing


numbers = [1, 2, 3, 5, 6, 7]

n = 7

result = find_missing_number(numbers, n)

print("Original Array:", numbers)
print("Missing Number:", result)

