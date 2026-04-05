Array1 = [0,1,2,3,4,5,6,7,8,9] #static array
Array2 = [] #dynamic array

Array1.append(11) #adds element at the edn of array/list
print(Array1)

Array2.extend([2,4,6]) #adds multiple elements at the end of array/list
print(Array2)

Array1.insert(1,5)#adds elements at specific position
print(Array1)

Array2.clear()
print(Array2)
