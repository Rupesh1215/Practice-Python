# unpacking is not only works on list it will work on any sequence data like string

# *_ allows to skip the unnecessary values 

person = ['Rupesh',21,'Student','India']

# manual work
# name = person[0]
# age = person[1]
# role = person[2]
# country = person[3]

# using unpacking
# name, age, role, country = person
# print(name,age,role,country)

# unpacking only required fields
name, *details, country = person
print(name)
print(details)
print(country)

*details,country = person
print(details)
print(country)

name,*details = person
print(name)
print(details)

name,*details,role,country = person
print(details)
print(role)
print(country)

value = 'Hello'
first,second,*rest = value
print(first)
print(second)
print(rest)

# Skipping unnecessary values
print("#"*20)
name,_,role,_ = person
print(name)
print(role)

# Skipping the values all at once
print("%"*20)
name,*_,country = person
print(name)
print(country)
