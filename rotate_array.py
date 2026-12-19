
def rotate_array(arr, k):

    n = len(arr)

    if n == 0:
        return arr

    k = k % n

    rotated = arr[-k:] + arr[:-k] if k else arr

    return rotated


numbers = [1, 2, 3, 4, 5, 6]

k = 2

print("Original Array:", numbers)
print("Rotated Array:", rotate_array(numbers, k))
