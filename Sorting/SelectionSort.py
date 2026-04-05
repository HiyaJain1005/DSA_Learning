Unsorted_Array = [4,9,8,3,2,1,23,-5]

def _swap_(myArray, index1, index2):
    #print(index1, " ", index2)
    #tempC = myArray[index1]
    #myArray[index1] = myArray[index2]
    #myArray[index2] = tempC
    myArray[index1], myArray[index2] = myArray[index2], myArray[index1]

    
#lets get the lenth of the array 
lenArray = len(Unsorted_Array)

#lets loop the array every time reduce by 1 from end
for eLoop in range(0, lenArray - 1):
    MaxVal = 0
    Index = 0
    
    #lets find out the max value in the array in given range
    for iLoop in range(0, lenArray - eLoop -1):
        if(Unsorted_Array[iLoop + 1] > Unsorted_Array[0]):
            if(Unsorted_Array[iLoop + 1] > MaxVal):
                MaxVal = Unsorted_Array[iLoop + 1]
                Index = iLoop + 1
            
    _swap_(Unsorted_Array, -1 * (eLoop + 1), Index)
    
    print( Unsorted_Array)
    
print(Unsorted_Array)