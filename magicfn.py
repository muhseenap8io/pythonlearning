class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value
    

a = Number(10)
b = Number(20)

print(a + b)



class Person:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return self.name

person = Person("John")

print(person)