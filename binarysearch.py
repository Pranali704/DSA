#Binary Search Code

arr = [1,2,3,4,5,6,]
key = 5
low = 0
high = len(arr) - 1
found = False
while low <= high:
    mid = (low + high) // 2
    if arr[mid] == key:
        print("Element found at position", mid + 1)
        found = True
        break
    elif key > arr[mid]:
        low = mid + 1
    else:
        high = mid - 1
if found == False:
    print("Element not found")