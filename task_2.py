import math


def binary_search(arr, x):
    low = 0
    high = len(arr) - 1
    mid = 0
    step = 0
    min = arr[0]
    max = arr[-1]

    # O(1) для пошуку за індексом. Це покращує продуктивність у випадках, коли шукане число виходить за межі списку.
    # Особливо для великих списків.
    if max < x:
        return f"The number is greater than the maximum number in the sorted list."
    elif min > x:
        return f"The number is smaller than the minimum number in the sorted list."
    
    while low <= high:
        step+=1
        mid = (high + low) // 2
        if arr[mid] < x:
            low = mid + 1
            if low > high and x <= arr[mid + 1] <= math.ceil(x):
                return (step, arr[mid + 1])
        elif arr[mid] > x:
            high = mid - 1
            if low > high and x <= arr[mid] <= math.ceil(x):
                return (step, arr[mid])
        else:
            return (step, arr[mid])

    return (step, -1)

arr = [round(x / 7, 3) for x in range(0, 1000)]
x = 68
result = binary_search(arr, x)
print(result)