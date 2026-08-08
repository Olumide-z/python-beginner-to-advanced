### TYPES
x = 6
u = 8
y = 6.7
z = 5 + 3j

print(type(x), type(y), type(z))

x1 = "45"
print(float(x1))
print(int(x1))
# print(complex(x1,u))

####### MATH OPERATORS
print(x + u) # Addition
print(x - u) # Subtraction
print(x * u) # Multiplication
print(x / u) # Division
print(x // u) # Floor Division
print(x % u) # Modulus - to check if a number is even or odd
print(x ** u) # Exponentiation - we are multiplying x by itself u times

x += 2 # x = x + 2
print(x)

####### Rounding 
# Getting aboslute (non-negative) value of a number
print(abs(2 - 10))

# Rounding numbers
import math

price = 36.886736
# floor() - round down
# ceil() - round top
# round() - the nearest whole number
print(round(price))
print(round(price, 2))
print(math.floor(price))
print(math.ceil(price))

# trunc() - cuts off the decimal part and keeps the whole number (no rounding)
print(math.trunc(price))

###### Random
import random

print(random.random())
print(random.randint(1,6))

####### Validations
x = 7.0
print(x.is_integer())

# isinstance - checks if a value belongs to a certain data type
print(isinstance(x, int))
print(isinstance(x, float))

# generate a random integer between 1 - 100 and check if the result is an even number
random_integer = random.randint(1, 100)
print(bool(random_integer % 2))