num=int(input("Enter the number "))
count = 0

is_prime=all(num%i!=0 for i in range(2,num))
 
# for i in range(2,num+1):
#     if num%i==0:
#         count = count+1

# if count>1:
if is_prime:
    print("The given number is prime")
else:
    print("the given number is  not prime")    

        