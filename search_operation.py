# Search operations using 
# startswith()
# endswith()
# in
# find()

# 1. startswith()
phone = "+9176598XXXXX"
print(phone.startswith("+91"))

url = "www.youtube.com"
print(url.startswith("www"))

# 2. endswith()
email = "rupesh@gmail.com"
print(email.endswith("gmail.com"))

# 3. in
print("@" in email)
print("outlook.com" in email)
print("76598" in phone)

# 4. find()
print(phone.find("7")) # Returns the indes of first matching character

name = "Rupesh Budati"
print(name.find("Bud")) # B is at 7th index

# Finding the phone number by ignoring the starting numbers represents country
phone = "+91-76598XXXXX"
number = phone.find("-")
print(f"Phone Number is : {phone[number+1 : ]}")

