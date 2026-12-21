
def two_sum(arr, target):
    seen = {}

    for i, num in enumerate(arr):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]

        seen[num] = i

    return []


numbers = [2, 7, 11, 15]
target = 9

result = two_sum(numbers, target)

print("Array:", numbers)
print("Target:", target)
print("Pair Indices:", result)

if result:
    print("Pair Values:", numbers[result[0]], numbers[result[1]])
else:
    print("No pair found")

