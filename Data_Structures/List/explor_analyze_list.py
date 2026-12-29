# Analyze - max(),min(),sum(),len()
# Existence Check - all(),any()
# Search Count - count(),index()
# Membership Identity - in, is
# Comparision - ==,>

numbers = [1,2,3,4,2,42]
print(f"Max : {max(numbers)}")
print(f"Min : {min(numbers)}")
print(f"Sum : {sum(numbers)}")
print(f"Length : {len(numbers)}")

print("$"*20)

print(f"All : {all(numbers)}")
print(f"All : {all([1,0,3])}")

print(f"Any : {any(numbers)}")
print(f"Any : {any([0])}")
print(f"Any : {any([0,2])}")

print("$"*20)

print(f"Count : {numbers.count(2)}")
print(f"Index : {numbers.index(2)}")
print(f"Index : {numbers.index(42)}")

print("@"*20)

print(f"4 in the list : {4 in numbers}")
print(f"50 is not in list : {50 not in numbers}")

