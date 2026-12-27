# Finding whether a name is present in the list or not

# names = ["Rupesh", "Ram", None, "Ravi"]
names = ["Rupesh", "Ram", "Ravi"]

for name in names:
    if name is None:
        print("Missing name found.")
        break
else: 
    print("No missing name is found")