import math

import random 

print(2 + 3)
print(5 - 8)
print(4 * 9)
print(7/2)
print(7 // 2)
print(9 % 2)   #remiander
print(2 ** 3)   #squareroot

x=2
x +=3
print(x)


price =35.84768439
print(round(price))
print(round(price,2))
print(math.floor(price))
print(math.ceil(price))
print(math.trunc(price))

print(random.random())
print(random.randint(1,6))





# Generate a random integer between 1 and 100
num = random.randint(1, 100)

print("Random number:", num)

# Check if it is even
if num % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")