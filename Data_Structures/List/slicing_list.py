# Accessing multiple values in a list at a time by using Slicing

name = list('Rupesh')
print(name[0:len(name)])
# Reversing the list
print(name[-1:-7:-1])

# Last two values
print(name[-2:-1])
print(name[-1:-3:-1])
print(name[4:])

# Matrix slicing
matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

print(matrix[:2])
print(matrix[1:])
print(matrix[2][:2])
print(matrix[:3][:3])