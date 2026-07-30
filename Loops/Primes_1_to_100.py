prime = True

for i in range(1, 101):
    if i < 2:
        prime = False
    else:
        for j in range(2,(int)(i*0.5)+1):
            if i % j == 0:
                prime = False
    if prime:
        print(f"{i} is prime")
    else:
        print(f"{i} is not a prime")
    prime = True
