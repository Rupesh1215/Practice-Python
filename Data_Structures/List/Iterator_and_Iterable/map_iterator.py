letters = ['a','b','c']
print(list(map(str.upper,letters)))

numbers = ['1','2','3']
print(list(map(int,numbers)))

names = [' Rupesh ',' Ravi','Gopi ']
for n in map(str.strip,names):
    print(n)