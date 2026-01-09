from datetime import datetime

"""
This is a string,
It is identified by "" or ''
"""

# 'A' =  ASCII Codes 
names = "Alfred .A"
print(type(names))

# Joining two strings

# Concatenation
greet = "Hi, my name is " + names
print(greet)

# Using the format key
greet = f"Hi, my name is also {names}"
print(greet)

"""
Integers & floats
Integers are represented by whole numbers
Floats are represented by decimal points
"""

# Integer
num = 3
print(type(num))

# Float
num1 = 6.2
print(type(num1))

# Operations

# Multiplication
print(num1 * num)
print(type(num1 * num))

# Addition
print(num1 + num)
print(type(num1 * num))

# Subtraction
print(num - 1)

# Division
print(num1 / num)

# Modulus
print(num1 % num)


"""
Boolean (bool)

Represented as True or False
"""
# Logic Operators  >, <, >=, <=, or/ ||, and / && , not/ !
print(num1 > num) # True = 1 , False = 0
print(False or True)
print(False and False)
print(not False)


## Composite datatypes
# These can store multiple datatypes with themselves

"""
Lists & Tuples 
Lists are linear collection of values indexed by their position with the datatype.
Tuples are immutable(Unchanged) lists.
These all begin their ordering from 0.
"""

## Lists (Array) 
arr =  [1.0, 2, 4, 5, 4, 34,23,23]
## Accessing the values in the array by their position
print(arr[1]) # prints 2
print(len(arr)) # Returns the size of the array
print(type(arr))

arr[0] = 98
print(arr)

## Tuples
tup = ("Ben", 1, 5, 5.5)
print(tup[0]) # prints "Ben"
print(len(tup)) # Returns the size of the array
print(type(tup))

## I can't reassign
## tup[0] = 98 # Won't work

## This will work because you are changing the value referenced by the variable
tup = (98, 1, 5, 5.5)
print(tup)

"""
Dictionary
This stores key and value pairs of any datatype (non-linear). 
They look like {key:value} separated by a full colon :.
"""

store = {"fruit":"mango", "price":2000.0, "date-of-purchase": datetime.now()}

print(store["fruit"])
print(store["price"])
print(store["date-of-purchase"])

store = [
    {"name":"Mango", "price":3000, "date-of-purchase": datetime.fromisoformat("2022-01-01")},
    {"name":"Apple", "price":2000, "date-of-purchase": datetime.fromisoformat("2022-01-01")},
    {"name":"Orange", "price":1000, "date-of-purchase": datetime.fromisoformat("2022-01-01")},
    {"name":"Banana", "price":500, "date-of-purchase": datetime.fromisoformat("2022-01-01")},
    {"name":"Grape", "price":100, "date-of-purchase": datetime.fromisoformat("2022-01-01")}
]

for fruit in store:
    print(f"Name of Fruit: {fruit['name']} \nPrice: {fruit['price']} \nDate of Purchase: {fruit['date-of-purchase']}\n")