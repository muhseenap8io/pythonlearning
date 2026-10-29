def fibnocci(n):
    a,b=0,1

    for _ in range(n):
        yield a
        a , b = b , a + b

for num in fibnocci(10):
    print(num) 


# without for loop need to use next
gen = fibnocci(5)

print(next(gen))  # 0
print(next(gen))  # 1
print(next(gen))  # 1
print(next(gen))  # 2
print(next(gen))  # 3


# without generator
def fibonacci(n):
    result = []

    a, b = 0, 1

    for _ in range(n):
        result.append(a)
        a, b = b, a + b

    return result

print(fibonacci(10))