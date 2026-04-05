def BinarySearch(arr,low,high,target):
    #Recursive check condition (Descending order) 
    if high >= low:
        
        # finding the mid of the array keeping in mind to avoid overflow and the new subarray indexes
        mid = (low +(high - low) // 2)
        
        if arr[mid]== target:
            return mid
        
        # if target is smaller than mid, then only left subarray will be searched and new high will be mid-1
        elif arr[mid]> target:
            return BinarySearch(arr, low, mid - 1, target)
        
        #if target is larger than mid, then only right subarray will be searched and new low will be mid+1
        else:
            return BinarySearch(arr, mid + 1, high, target)
    else:
        return -1
    
SampleArray = [10, 20, 30, 40, 50, 60, 70, 80, 90]
target = 30

result = BinarySearch(SampleArray, 0, len(SampleArray)-1, target)
if result != -1:
    print("Element is present at index", str(result))