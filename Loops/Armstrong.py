n = int(input("Enter a number: "))
ip = n
armstrong = 0
while(n > 0):
    rem = n % 10
    armstrong += (rem * rem * rem)
    n //= 10
if armstrong == ip:   
    print(f"{ip} is Armstrong")
else:
    print(f"{ip} is not an Armstrong")
