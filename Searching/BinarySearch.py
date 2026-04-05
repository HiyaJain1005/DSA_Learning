def BinarySearch(arr,target):
    low = 0
    high = len(arr) -1
    
    while low <= high:
        # Calculating mid index by keeping in mind to avoid overflow and the new subarray bounds
        mid = (low + (high - low) // 2)
        # Checking if target is present at mid
        if arr[mid] == target:
            return mid
        # If target is greater than mid index, ignore left half and increase low limit bound
        elif arr[mid] < target:
            low = mid +1
        # If target is smaller than mid index, ignore right half and decrease high limit bound
        else:
            high = mid -1
    return -1

SampleArray = [2,3,4,10,40]
target = 10
result = BinarySearch(SampleArray,target)
if result != -1:
    print("Element is present at index", str(result))   