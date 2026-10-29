students = {
    "John": 80,
    "Alice": 95,
    "Bob": 70

}

# result = sorted(iterable,key=None,reverse=True)

result = sorted(students.items(),key=lambda x:x[1])

print(result)

print(students.items())

