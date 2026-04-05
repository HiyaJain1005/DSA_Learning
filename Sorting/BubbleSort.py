def BubbleSort(Unsorted_Array):
    length = len(Unsorted_Array) 
    
    for iLoop in range(0, length):
        swapped = False
        for jLoop in range(0, length - iLoop - 1):
            if Unsorted_Array[jLoop] > Unsorted_Array[jLoop + 1]:
                Unsorted_Array[jLoop],Unsorted_Array[jLoop + 1] = Unsorted_Array[jLoop + 1],Unsorted_Array[jLoop]
                swapped = True
        print(Unsorted_Array) 
        if swapped == False:
            print("Breaking Here, iLoop: ", iLoop)
            break
            
Test_array = [6,5,1,3]
BubbleSort(Test_array)
#print(Test_array)     