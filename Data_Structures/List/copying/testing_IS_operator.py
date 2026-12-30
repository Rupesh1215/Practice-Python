import copy

matrix = [
    ['a','b'],
    ['c','d']
]
 # Assignment
copy1 = matrix
print("Is Reference :",copy1 is matrix)

# Shallow copy
copy2 = copy.copy(matrix)
print("Is Reference (shallow copy):",copy2 is matrix)
print("Sharing Lists?",copy2[0] is matrix[0])

# DeepCopy
copy3 = copy.deepcopy(matrix)
print("Is Reference (deep copy):",copy3 is matrix)
print("Sharing Lists?",copy3[0] is matrix[0])