# Ensure domain is not banned

domain = "gmail.com"
banned_domain = ["scam.com","outlook.com","fake.com","freedom.ai.com"]

print(domain in banned_domain)
print(domain not in banned_domain)