# Instead of combining two different list, zip() allows to pair them up.
# It pairs them in tuple inside the list

letters = ['a','b','c','d','e']
numbers = [1,2,3,4]
comb = list(zip(letters,numbers)) # zip will left those extra values in the list. It will combine based on the smallest list 
print(comb)

# Combining with a string
comb2 = list(zip(letters,numbers,"Hlo"))
print(comb2)

# A real world scenario
names = ['Rupesh','Ravi','Gopi']
ids = [101,102,103]
print(list(zip(ids,names))) # Names and IDs should have to match accordingly.