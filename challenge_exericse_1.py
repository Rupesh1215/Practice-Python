# Convert a messy string into understandable message
messy_string = "968-Rupesh, ($_data engineering);; 21y  "
name = messy_string[4:10]
role = messy_string[15:31]
age = messy_string[-5:-3]
print(f"Name : {name} | Role : {role} | Age = {age}")