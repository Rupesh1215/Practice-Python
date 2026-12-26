# Check if user's name is not empty and the age is greater than or equal to 18

name = input("Enter user's name : ")
age = int(input("Enter user's age : "))

if name.strip() and age >= 18 :
    print(f"Name is not empty {name} and Age is greater than or equal to 18 {age}")
else:
    print("Name is empty")