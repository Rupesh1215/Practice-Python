# Generate a random number in between 1 to 100 and check if the result is even number
import random

# Generating a ranodm number in between 1 to 100
random_number = random.randint(1,100)
print(random_number)

if random_number % 2 == 0 :
    print(f"Random Number {random_number} is even")
else : 
    print(f"Random Number {random_number} is odd")

