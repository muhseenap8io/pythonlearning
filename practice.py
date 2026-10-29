# 0,1,1,2,3,5,8



def fibnocci(n):
 a,b=0,1
 result=[]
 for _ in range(n):
  result.append(a)
  a,b=b,a+b
 return result  

print(fibnocci(8))

def fibnocc(n):
 a,b=0,1

 for _ in range(n):
  yield a
  a,b=b,a+b

for num in fibnocc(10):
 print(num)  


students = {
    "John": 80,
    "Alice": 95,
    "Bob": 70
}


result = sorted(students.items(),key=lambda x:x[1])

print(result)
print(sorted(students.items(),key=lambda x:x[0],reverse=True))


def handle_by_zero(func):
 def wrapper(*args,**kwargs):
  try:
   return func(*args,**kwargs)
  except ZeroDivisionError:
   return {"message":"Zero can be divided by zero"}
 return wrapper

@handle_by_zero
def divide(a,b):
 return a/b 

print(divide(5,0))