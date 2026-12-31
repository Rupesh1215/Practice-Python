# Lambda functions are a name less functions

multiple = lambda x: x*2
print(multiple(2))

add = lambda x,y: x+y
print(add(10,21)) 

check = lambda i: i in "python"
print(check("n"))

# Printing a table using lambda funtions

num = int(input("Enter a number : "))

multiple = lambda x,y: x*y
for i in range(0,11):
    print(f"{num} * {i} = {multiple(num,i)}")