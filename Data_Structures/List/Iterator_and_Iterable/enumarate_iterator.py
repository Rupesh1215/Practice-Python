# enumarate is a built-in iterator in python which returns index position and value in the Iterable
lst = ['a','b','c']

print(list(enumerate(lst))) 

for index,value in enumerate(lst):
    print(index,value)