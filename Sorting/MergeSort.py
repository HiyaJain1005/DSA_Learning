def merge_sort(arr):
    
    if len(arr) > 1:
        left_array = arr[:len(arr)//2] 
        right_array = arr[len(arr)//2:]
        
        merge_sort(left_array)
        merge_sort(right_array)
        
        iLoop = 0 #left array index
        jLoop = 0 #right array index
        kLoop = 0  #merged array index
        
        while iLoop < len(left_array) and jLoop < len(right_array):
            if  left_array[iLoop] < right_array[jLoop]:
                arr[kLoop] = left_array[iLoop]
                iLoop += 1  
            else:
                arr[kLoop] = right_array[jLoop]
                jLoop += 1  
            kLoop += 1

        while iLoop < len(left_array):
            arr[kLoop] = left_array[iLoop]
            iLoop += 1
            kLoop += 1      
        while jLoop < len(right_array):
            arr[kLoop] = right_array[jLoop]
            jLoop += 1
            kLoop += 1  

sample_array = [38, 27, 43, 3, 9, 82, 10]
merge_sort(sample_array)    
print("Sorted array is:", sample_array)