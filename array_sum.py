
def array_sum(arr):
    total = 0

    for num in arr:
        total += num

    return total


numbers = [10, 20, 30, 40, 50]

result = array_sum(numbers)

print("Numbers:", numbers)
print("Total Sum:", result)

