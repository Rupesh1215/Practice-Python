# any() if any value is true it returns true
# all() every value must be true to return true

# First try
email = ""
phone = ""
name = ""

print(any([email,phone,name]))
print(all([email,phone,name]))

# Second try
email = "rupesh@gmail.com"
phone = "76598XXXXX"
name = ""

print(any([email,phone,name]))
print(all([email,phone,name]))

# Third try
email = "rupesh@gmail.com"
phone = "76598XXXXX"
name = "Rupesh"

print(any([email,phone,name]))
print(all([email,phone,name]))