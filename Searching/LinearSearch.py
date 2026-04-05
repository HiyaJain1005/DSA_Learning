def LinearSearch(arr, target):
    
    for index in range(0, len(arr)):
        if (arr[index]== target):
            return index
    return -1

SampleArray =[4,3,5,6,7,9,8,1]

result = LinearSearch(SampleArray, 9)
print("Element found at index:", result)    