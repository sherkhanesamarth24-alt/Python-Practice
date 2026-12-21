
def array_intersection(arr1, arr2):

    result = []
    seen = set(arr2)

    for num in arr1:

        if num in seen:
            result.append(num)
            seen.remove(num)

    return result


array1 = [10, 20, 30, 40, 50]
array2 = [20, 40, 60, 80, 10]

result = array_intersection(array1, array2)

print("First Array:", array1)
print("Second Array:", array2)
print("Common Elements:", result)

