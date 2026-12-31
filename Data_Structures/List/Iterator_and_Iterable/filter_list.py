# Filter() is a function which helpts to remove unvalid data from the list

letters = ['a','b','',None,'c',False]

# Filters the empty => '', None and False values
print(list(filter(None,letters)))

# Filters the false values like None, "", False
print(list(filter(bool,letters)))

names = ['Rupesh','123','Ravi','234','124']

# Filters the string numbers.
print(list(filter(str.isalpha,names)))

for n in filter(str.isalpha,names):
    print(n)