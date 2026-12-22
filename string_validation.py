# String Validation
# isalpha() => checks a string consists of all characters
# isnumeric() => checks whether a string consists of all numbers

# isalpha()
name = "Rupesh"
print(name.isalpha())

name = "Rupesh15"
print(name.isalpha()) # Even a single number will results in false

# isnumeric
num = "123456789"
print(num.isnumeric())

num = "123456789o"
print(num.isnumeric()) # False because of "o"

num = "3.12"
print(num.isnumeric()) # Float