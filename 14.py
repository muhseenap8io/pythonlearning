size = int(input("Enter the size of the array :  "))

result=[]
array1=[]
array2=[]

for i in range(size):
  row = list(map(int,input("Enter the values of first array ").split()))
  array1.append(row)

for i in range(size):
  row = list(map(int,input("Enter the values of second array ").split()))
  array2.append(row) 

print("first array",array1) 
print("second array",array2)


for i in range(size):
   sum =[]
   for j in range(size):
      sum.append(array1[i][j] + array2[i][j])

   result.append(sum)


print("Result arrray : ", result)


