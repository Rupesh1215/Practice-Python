# Check if a username is string, is not None, and is longer than 5 characters

username = input("Enter username : ")

if len(username.strip()) > 5 : 
    print(type(username))
    print("Conditions meet")
else:
    print("Conditions not meet")

print(isinstance(username,str))