numbers = [3, 9, 4, 1, 7]
def insertion_sort(arr):
    for i in range(1, len(arr)):
        num = arr[i]  # element to be inserted
        j = i - 1     # index of the previous element
        while j >= 0 and arr[j] > num:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = num  # insert the element in the correct position
    return arr

print(insertion_sort(numbers))
