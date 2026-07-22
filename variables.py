""" Shipt + Alt + A """
# Ctrl + / 


# In Python, variables are containers used to store data values.

""" variable name    operator   value  """



# 1. String Type Variable

""" A string variable in Python is used to store text.
 In Python, strings are wrapped in either
   single quotes ('...'), double quotes ("..."),
     or triple quotes ('''...''' / """   """). """



# Using single quotes
first_name = 'Alice'
last_name = 'Python Variable name'

# Using double quotes (useful if your text contains an apostrophe)
message = "It's a beautiful day!"
another_message = "This is another Message"

# Using triple quotes (for multi-line strings)
description = """This is a string
that spans across
multiple lines."""
details = """ hello! 
This is triple quotes variable """
print(details)

# Common String Operations
greeting = "Hello, " + "world!"  # Output: "Hello, world!"

print(first_name,message,description,greeting)



# 2. Number Variables

"""
In Python, a number variable is a container used to store numerical data.
 Unlike many other programming languages,
   you don't need to explicitly declare the data type;
     Python automatically recognizes whether 
     the number is a whole number, a decimal,
       or a complex number based on the value you assign.

 """

# Integer : An integer is a whole number (positive, negative, or zero) without any decimals.


age = 25
temperature = -4
print(temperature)
score = 100



# Float : A float (floating-point number) is a number that contains a decimal point, representing real numbers.
price = 19.99
pi = 3.14159
weight = -65.5
print(pi)

# Complex : A complex number is written with an imaginary part denoted by j (often used in advanced mathematics and engineering).

z = 3 + 5j

# Checking a Variable's Type

x = 10
y = 10.5
print(x,y)

print(type(x))  # Output: <class 'int'>
print(type(y))  # Output: <class 'float'>

# Type Conversion

# Converting float to int (drops the decimal part)
price = 99.99
int_price = int(price)  # Becomes 99

# Converting int to float
age = 25
float_age = float(age)  # Becomes 25.0

age2= 73.2
print(int(age2))

int= 50 
print(float(int))



#  3. List typed variable

""" 
In Python, a List is a built-in data type
used to store a collection of items in a single variable.
Lists are one of the most versatile and frequently
used data structures in Python.
"""

# Creating a List
# A list of strings
fruits = ["apple", "banana", "cherry"]
print(fruits)

# A list of numbers
numbers = [1, 5, 8, 12, 20]

# A list with mixed data types
mixed_list = ["John", 25, 5.9, True]
print(mixed_list)

# An empty list
empty_list = []
print(empty_list)

# Key Characters of Lists
"""
Ordered: The items have a fixed order that will not change unless you explicitly alter the list.

Indexed: Each item has a position number starting from zero (0).

Mutable: You can add, remove, or change items after the list is created.

Allows Duplicates: Lists can have multiple items with the exact same value. 
"""

