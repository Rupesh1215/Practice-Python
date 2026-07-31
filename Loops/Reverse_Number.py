n = int(input("Enter a number: "))
ans = 0
while(n > 0):
    rem = n % 10
    ans = (ans*10) + rem
    n //= 10
print(ans)