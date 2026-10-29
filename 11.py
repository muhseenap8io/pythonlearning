limit = int(input("Enther the limit of the array "))
sum = 0

for i in range(limit):
    value = int(input())
    if value%2==0:
        sum=sum+1

print("Even number count is ", sum)        