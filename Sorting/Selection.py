def Selection_Sort(Unsorted_Array):
    #length of the array
    length = len(Unsorted_Array)
    
    count = 0
    for iLoop in range(0, length - 1):
        minIndex = iLoop
        
        for jLoop in range(iLoop + 1, length):
            count += 1
            if Unsorted_Array[jLoop] < Unsorted_Array[minIndex]:
                minIndex = jLoop
        #print(minIndex)       
        Unsorted_Array[iLoop], Unsorted_Array[minIndex] = Unsorted_Array[minIndex], Unsorted_Array[iLoop]
        print(Unsorted_Array)
        print(count)
    #return Unsorted_Array

Test_Array = [10,3,9,2,1,6,5]
Selection_Sort(Test_Array)
print(Test_Array)