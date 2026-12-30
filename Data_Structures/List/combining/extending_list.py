# Instead of creating a new list to combine two different lists.
# extend() method allows one of the list to extend for combining the list

letters = ['a','b','c','d']
numbers = [1,2,3,4]
numbers.extend(letters)
print(numbers)