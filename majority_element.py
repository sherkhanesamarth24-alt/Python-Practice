
def majority_element(arr):

    candidate = None
    count = 0

    for num in arr:

        if count == 0:
            candidate = num

        if num == candidate:
            count += 1
        else:
            count -= 1

    # Verify the candidate
    if arr.count(candidate) > len(arr) // 2:
        return candidate

    return -1


numbers = [2, 2, 1, 2, 3, 2, 2]

result = majority_element(numbers)

print("Original Array:", numbers)
print("Majority Element:", result)

