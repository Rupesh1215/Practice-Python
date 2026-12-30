# deepcopy is not a built-in method, to use it we need to import the copy module

import copy

matrix = [
    ['a','b'],
    ['c','d']
]

matrix_copy = copy.deepcopy(matrix)
matrix[1].pop()
matrix_copy[0].append('x')
print('Original : ',matrix)
print('Copy :',matrix_copy)