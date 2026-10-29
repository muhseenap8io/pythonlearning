from functools import wraps
def handle_zero_division(func):
    @wraps(func)
    def wrapper(a, b):
        try:
            return func(a, b)
        except ZeroDivisionError:
            return "Cannot divide by zero"

    return wrapper

@handle_zero_division
def divide(a, b):
    return a / b


print(divide(10, 2))
print(divide(10, 0))

print(divide.__name__)  # Output: add
print(divide.__doc__)

def hacle_by_zeo(func):
    def wrapper(*arg,**kwargs):
        try:
         return func(*arg,**kwargs)
        except ZeroDivisionError:
          return "Cannot divide by zero"

    return wrapper  

@hacle_by_zeo
def divide2(a,b):
   return a/b

print(divide2.__name__)  # Output: add
print(divide2.__doc__)



# def multiply_each_item(func):
#    def wrapper(a,b):
#       try:
#          return func(a,b)
#       except ZeroDivisionError:
#          return "Cannot be multipy it" 
#       return wrapper   


# @multiply_each_item
# def multi(a,b):
#    return a*b         