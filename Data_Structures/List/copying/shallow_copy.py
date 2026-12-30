letters = ['a','c','b']
letters_copy = letters.copy()
letters_copy.append('z')
print('Original :',letters)
print('Copy :',letters_copy)

# Matrix
matrix = [
    ['a','b'],
    ['c','d']
]

matrix_copy = matrix.copy()
matrix.pop()
matrix_copy[0].append('z')
print(matrix)
print(matrix_copy)

# Here is the problem
# Python will not go deep into the copying every level.
# To rectify it deepcopy()