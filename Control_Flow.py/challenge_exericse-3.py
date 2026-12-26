# Check if user's email is not empty, contain '@', and end with '.com'

email = input("Enter email : ")

if email.strip() and '@' in email and email.endswith('.com') : 
    print("Conditions meet")
else:
    print("Conditions not meet")