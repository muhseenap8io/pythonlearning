limit = int(input("Enter the size"));
arr=[]

print("Enter the values ");

for i in range(limit):
    value=int(input("Enter the values "))
    arr.append(value)

for i in range(limit):
    for j in range(i+1,limit):
        if arr[i]<arr[j]:
           temp=arr[i]
           arr[i]=arr[j]
           arr[j]=temp

print("Sorted array : ", arr)        


array = list(map(int,input("Enter the values now ").split(" ")))

array.sort(reverse=True)

print("Sorted array :", array)

