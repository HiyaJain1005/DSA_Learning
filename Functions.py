a = 10
b = 3
def Total(x,y):
    x = 5
    return x + y

#print(Total(a,b))
#print(a)

def TotalSum(x,y):
    Total = x
    x[0] = 10
    y = 7
    return Total,y

x1 = [4,3,2]
x2 = 4
CalculatedValue = TotalSum(x1,x2)    
#print(CalculatedValue)
#print(x1,x2)

def TotalMagic(fValue,sValue,finalValue):
    finalValue= fValue + sValue

a1 = [10]
b1 = [20]
c1 = [0]
TotalMagic(a1[0],b1[0],c1[0])
print(c1)


def TotalMagic(fValue, sValue, finalValue):
    finalValue = fValue + sValue

val_int = [10,20,0]

TotalMagic(val_int[0], val_int[1], val_int[2])
print(val_int)

def magic_add (val_intTemp):
    val_intTemp[2] = val_intTemp[0] + val_intTemp[1]
    
magic_add(val_int)
print(val_int)