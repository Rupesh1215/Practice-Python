# 1. floor()
import math

price = 453.33325534
print(type(price))
print(math.floor(price))

a = 5 / 2
print(a)
print(math.floor(a))
print(int(a))

# 2. ceil()
price = 42.32353
print(math.ceil(price))
print(int(price))

b = 3 / 2
print(b)
print(math.ceil(b))
print(int(b))

# 3. Round()
# round() => rounds nearest whole number
# if result is midlle then python will select nearest even number
# can control the result of how many decimals needs to be appear
c = 13.22333
print(round(c))

c = 16.23453
print(round(c))

c = 15.55
print(round(c))

c = 5.5
print(round(c))

division = 10 / 3
print(division)
print(round(division,2))
