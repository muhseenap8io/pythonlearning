my_string = input("Enter the string : ")

reversed_string=""
length=len(my_string)
for i in range(length-1,-1,-1):
  reversed_string=reversed_string+my_string[i]
   
# if reversed_string==my_string:

if my_string==my_string[::-1]:  
  print("this is palindrome")
else:
  print("this is not palindrome ")  