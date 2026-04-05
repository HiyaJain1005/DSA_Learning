def insertion_sort(arr):
    
    # traversing through index 1 to len(arr) leaving index 0 as it is already sorted
    for iLoop in range(1, len(arr)):
        # seeting jloop to iLoop so that it will compare with previous elements only
        jloop = iLoop
        #keeping jloop greater than 0 to avoid going out of index
        while jloop > 0 and arr[jloop] < arr[jloop - 1]:
            arr[jloop], arr[jloop - 1] = arr[jloop - 1], arr[jloop]
            # decrementing jloop to continue comparing with previous elements
            jloop -= 1  
            
sample_array = [12, 11, 13, 5, 6]
insertion_sort(sample_array)
print("Sorted array is:", sample_array)