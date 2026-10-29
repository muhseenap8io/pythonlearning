# name = 'Alex'
# age = 24
# salary = 140000
# is_developer= False
# data =None

# my_list=['sfgf','fghjkdhgj','fhkgjkfdh','fjgdfjkgl']

# user = {
#     "id": 1,
#     "name": "Alex",
#     "age": 30
# }

# print(name,age,salary,is_developer)
# print(type(data))
# print(len(name))
# print(f'My name is {name}')

# print(my_list)
# my_list.append('glfgklj')
# print(my_list)

# for items in my_list:
#  print(items)   


# print(user["age"])

# numbers=[2,4,8,6]
# result=[i * 3  for i in numbers]
# print(result)


# users = [
#     {"id": 1, "name": "Alex", "age": 25},
#     {"id": 2, "name": "John", "age": 30},
#     {"id": 3, "name": "David", "age": 22}
# ]

# def get_matching_user(user_id):
#   for user in users:
#    if user['id']==user_id:
#      return user
#   return None

# print(get_matching_user(3))
# print(get_matching_user(9))

# def get_adult_users():
#   mens=[]
#   for user in users:
#     if user['age']>=30:
#       mens.append(user)
#   return mens

# print(get_adult_users())

# def get_users_name():
#   names=[]
#   for user in users:
#    names.append(user["name"])
#   return names
# print(get_users_name()) 


def calculate_average(*numbers):
    sum=0
    count=len(numbers)
    for i in numbers:
        sum= sum+ float(i)
    avg=sum/count
    return avg 

print(calculate_average("10","20","30")) 



    