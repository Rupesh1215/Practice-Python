# Check if the user is either admin or moderator, and either they are not banned or they've verified their email

user = input("Enter your role(admin,moderator) : ")
banned = False
email_verified = False

if user in ["admin","moderator"] and not banned and email_verified:
    print(f"""User is {user}
Banned - {banned}
Verified Emai - {email_verified}""")
else:
    print("Conditions not meet")