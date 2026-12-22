name = "Rupesh  ".rstrip()
print(name)

name = "  Rupesh".lstrip()
print(name)

#removing any value at any place
value = "###aa###".strip("#")
print(value)

value = "__Hello Everyone".strip("_")
print(value)

#Finding the spaces in a sentence
profession = "  Student"
print(len(profession)) #Actual Length of the variable
print(len(profession.strip())) #Length of the variable after removing the spaces 


#Checking whether strip can remove extra spaces between words
test = "Hi!   How are you?".strip()
print(test) #Strip will remove whitespaces only at the beggining and end of the string.

#If you want to remove extra space in between the strings use .join() along with .split()
test = " ".join("Hi!  How are you? ".split()) #split breaks each string into separate ['Hi!', 'How', 'are', 'you?'] and join will combines them with a space in between them.
print(test)