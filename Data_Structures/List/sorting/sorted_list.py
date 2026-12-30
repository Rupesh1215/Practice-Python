# Sorted() is a function which will sort the list without changing the original list 

letters = ['c','a','b']
new_list = sorted(letters)
print("New List :",new_list)
print("Original List :",letters)

# Descending order
new_list = sorted(letters,reverse=True)
print(new_list)