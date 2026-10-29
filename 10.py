size = int(input("Enter the size of arrays: "))
arr = []
arr2 = []
print("Enter the value oa arr 1 : ")
for i in range(size):
    value = int(input())
    arr.append(value)

print("Enter the value oa arr 2 : ")
for i in range(size):
    value = int(input())
    arr2.append(value)

for i in range(size):
    temp=arr[i]
    arr[i]=arr2[i]
    arr2[i]=temp

print("After the swap arr1 ",arr )    
print("After the swap arr2 ",arr2 )  



array1 = list(map(int,input("Enter the values of Array1 : ").split()))
array2 = list(map(int,input("Enter the values of Array2 : ").split()))

array1,array2=array2,array1

print("After the swap arr1 ",array1 )    
print("After the swap arr2 ",array2 )


