n = int(input("Enter number for Fibonacci Series : "))

fi = 0
se = 1

print(fi,end=" ")
print(se,end = " ")
for i in range(1, n+1):

    third = fi+se
    fi = se
    se = third
    print(third,end = " ")

