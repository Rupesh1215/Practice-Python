# for acts like a if statement
# else will only executes when for loop successfully completes all it's iterations
# if not else statement will not execute

#items = [1,3,4,5,3,4,5,8]
items = [1,3,5,7]

for item in items:
    if item % 2 == 0:
        print(f"Found a even number : {item}")
        break
else:
    print("Loop run successfully")
    print('All are odd numbers')