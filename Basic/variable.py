""" Variables are containers for storing data values.
Python has no command for declaring a variable. """

x = 5
y = "Harsh Patel"
print(x)
print(y)

z = 4       # x is of type int
z = 'Harsh' # x is now of type str
print(z)

a = str(3)    # x will be '3'
b = int(3)    # y will be 3
c = float(3)  # z will be 3.0
print(a,b,c)

print(type(x))
print(type(y))
print(type(a))
print(type(b))

#python is case-sensitive 
h = 4
H = "Harsh"
print(h,H)
#A will not overwrite a

"""
Variable Names
A variable can have a short name (like x and y) or a more descriptive name (age, carname, total_volume).

Rules for Python variables:
A variable name must start with a letter or the underscore character
A variable name cannot start with a number
A variable name can only contain alpha-numeric characters and underscores (A-z, 0-9, and _ )
Variable names are case-sensitive (age, Age and AGE are three different variables) 
"""
myvar = "Harsh"
my_var = "Harsh"
_my_var = "Harsh"
myVar = "Harsh"
MYVAR = "Harsh"
myvar2 = "Harsh"

print(myvar)
print(my_var)
print(_my_var)
print(myVar)
print(MYVAR)
print(myvar2)

# Many Values to Multiple Variables
# x, y, z = "Orange", "Banana", "Cherry"
# print(x)
# print(y)
# print(z)

# One Value to Multiple Variables
# x = y = z = "Orange"
# print(x)
# print(y)
# print(z)

# Unpack a Collection
fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print(x)
print(y)
print(z)