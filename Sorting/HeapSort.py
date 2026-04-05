Test_Array = [1,9,-6,8,10,6,5,3,21]

def heapify_done(Unsorted_Array,lengthOfArray, rootIndex):
    largestIndex = rootIndex
    left_childIndex = 2*rootIndex + 1
    right_childIndex = 2*rootIndex + 2
    
    if lengthOfArray > left_childIndex and Unsorted_Array[left_childIndex] > Unsorted_Array[largestIndex]:
        largestIndex = left_childIndex
    
    if lengthOfArray > right_childIndex and Unsorted_Array[right_childIndex] > Unsorted_Array[largestIndex]:
        largestIndex = right_childIndex

    if largestIndex != rootIndex:
        Unsorted_Array[largestIndex], Unsorted_Array[rootIndex] = Unsorted_Array[rootIndex], Unsorted_Array[largestIndex]
        #print(Unsorted_Array)
        heapify_done(Unsorted_Array, lengthOfArray, largestIndex)
    
for iloop in range(len(Test_Array)//2 - 1 , -1, -1):
    heapify_done(Test_Array,len(Test_Array),iloop)
    #print(Test_Array)

for iloop in range(len(Test_Array) - 1, 0 , -1):
    Test_Array[iloop], Test_Array[0] = Test_Array[0], Test_Array[iloop]
    heapify_done(Test_Array, iloop, 0)

print(Test_Array)