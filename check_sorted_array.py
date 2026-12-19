

def is_sorted(arr):

    for i in range(len(arr) - 1):

        if arr[i] > arr[i + 1]:
            return False

    return True


numbers = [10, 20, 30, 40, 50]

if is_sorted(numbers):
    print("Array is Sorted")
else:
    print("Array is Not Sorted")
s
