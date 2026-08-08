# to set shortcut for running python -
# 1. Shift + Ctrl + p
# 2. Preferences
# 3. Keyboard Shortcuts
# 4. Search for "Run Python File" and set your desired shortcut


# Functions
# 1- Python Built-in Functions, eg Print etc
# 2 - User Defined Functions
# 3 - Third party Functions eg pandas, numpy, matplotlib etc

print("Hi, this is my first python codes")

# Python special characters
print("Hello \"World\"")
print("Path: C:\\Users\\Olumide")
print("Message 1 \nMessage 2")
print("Message 1 \tMessage 2")

print("""
    Your Learning Path: 
    \t- Python Basics 
    \t- Data Engineering 
    \t- AI
    """
    )

# VARIABLES
name = "Olumide"
language = 'Python'

print("My name is", name)
print(name, "is learning", language)
print(name, "wants to become", language, "experts")

# Input function
username = input('Enter your name: ')
print("You are", username)

# DATA TYPES
# No values - none
# Single values (Primitive Types) - int, float(example 3.14), bool, str
# Multiple values (Data Structures, Collections containers) - list, tuple, set, dict

a = 10 #int
b = 3.14 #float
c = True #bool
d = "Hello, World!" #str
e = None #none

# functions - Independent block of code
# Methods - Functions that are associated with an object
print(type(a))   # <class 'int'>
print(len(d))    # 13
print(d.upper()) # HELLO, WORLD!
print(a.bit_length()) # 4
