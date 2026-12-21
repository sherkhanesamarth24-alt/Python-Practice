
def count_even_odd(arr):
    even = 0
    odd = 0

    for num in arr:
        if num % 2 == 0:
            even += 1
        else:
            odd += 1

    return even, odd


numbers = [10, 15, 20, 25, 30, 35, 40]

even, odd = count_even_odd(numbers)

print("Numbers:", numbers)
print("Even Count:", even)
print("Odd Count:", odd)
