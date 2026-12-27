# Access and read
lst = list('abcd')
print(lst)

# Indexing
for i in range(len(lst)):
    print(lst[i])

# Negative Indexing
print("=" * 20)
print("Negative Indexing")
print(lst[-1])
print(lst[-3])
print(lst[-2])

# Matrix Indexing 
print("=" * 20)
print("Matrix Indexing")
matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
print(matrix[0][0])
print(matrix[1][1])
print(matrix[2][2])

print("Complete matrix : ")
for i in range(len(matrix)):
    for j in range(len(matrix)):
        print(matrix[i][j],end = " ")
    print()