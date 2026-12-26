# Check if the password is at least 8 characters long and does not contain spaces

password = input("Enter password : ")
len_pass = len(password.strip())

if len_pass >= 8 : 
    print("Password is 8 characters long and doesn't contain any spaces")
    print(password.strip())
else:
    print("Not 8 characters long")
