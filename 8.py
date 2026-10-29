limit = int(input("Entr thr limit : "))
sum = 0
for i in range (1,limit):
 if i%2 !=0:
  sum+=i
print("sum of odd : ",sum)  