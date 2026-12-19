
def maximum_difference(arr):

    if len(arr) < 2:
        return None

    min_value = arr[0]
    max_difference = arr[1] - arr[0]

    for i in range(1, len(arr)):

        difference = arr[i] - min_value

        max_difference = max(
            max_difference,
            difference
        )

        min_value = min(
            min_value,
            arr[i]
        )

    return max_difference


numbers = [7, 1, 5, 3, 6, 4]

result = maximum_difference(numbers)

print("Original Array:", numbers)
print("Maximum Difference:", result)

