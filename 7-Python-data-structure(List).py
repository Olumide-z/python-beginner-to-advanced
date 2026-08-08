# it is a way of organizing and storing data so it can be used efficiently
# List - common - [10, 10, 20]
# How to create a new list
empty = []
letters = ["a", "b"]

empty = list()
letter = list('Python')
print(letter)

# Nested lists
matrix = [
    ['a', 'b'],
    ['c', 'd'],
    ['f', 'g']
]

# Access and Read 
list1 = ['a', 'b', "c", 'd']
print(list1[0])
print(matrix[2][0])

# slicing
print(list1[:2]) #['a', 'b']
print(list1[2:]) #['c', 'd']
print(list1[0:1]) #['a']
print(matrix[1:]) # ['c', 'd']
print(matrix[2][:1]) # ['f']

# Unpacking Lists
person = ['John', 25, 'Male', 'Engineer']
# name, age, gender, occupation = person
name, *details = person
print(name)
print(details)

# unpacking rules
# 1- number of variables must be matching
# 2 - astericks collects leftovers
# 3 - you can unpack any sequence (list, tuple, string etc)

# skipping item using the underscore
person2 = ['John', 25, 'Male', 'Engineer']
name, _, _, occupation = person2
print(person2)

# Explore and Analyze
numbers = [1, 5, 2, 4, 3]
numbers2 = [1, 5, 2, 4, 3]
print('Max:', max(numbers))
print('Min:', min(numbers))
print('Length:', len(numbers))
print('Sum:', sum(numbers))

# all - returns true if all values are True
print('All:', all(numbers))
print('Any:', any(numbers))

print("Count:", numbers.count(5))
# index - returns the position of the first occurrence of a value
print("Index:", numbers.index(5))
print(4 in numbers)
print(4 not in numbers)
print(numbers == numbers2)
print(numbers is numbers2) # False

# changing list
# Add item
# 1 - append - at the back of the list
letters = ['a', 'b']
letters.append('x')
letters.append('y')
print(letters)

# 2 - insert
letters.insert(0, "c")
letters.insert(2, "d")
print(letters)

matrix = [
    ['a', 'b'],
    ['c', 'd'],
    ['f', 'g']
]

matrix[1].append('x')
matrix[0].insert(0, 'z')
print(matrix)

###### Removing data in the list
# 1 - clear, removing everything
letters.clear()
print(letters)
# 2 - remove - by value
newLetters = ['a', 'b', 'c', 'D', 'e']
newLetters.remove('b')
# 3 Pop - by position
# Pop change our list and also returns something back to us
removed = newLetters.pop()
print(newLetters)
removed = newLetters.pop(2)
print(f"{newLetters}, removed item:{removed}")

matrix[1].remove('d')

##### update data list
newLetters[0] = 'm'
print(newLetters)

### sorting list
values = ['c', 'b', 'a']
values.sort()
print(values)
values.sort(reverse = True)
print(values)

# sorted to sort the data without changing the original list
values = ['c', 'b', 'a']
new_list = sorted(values)
print(values)
print(new_list)
new_list = sorted(values, reverse=True)

# Reverse, to reverse our list, no sorting
values.reverse()
new_list2 = reversed(values)

# Copying list
# 1 - using the shallow copy method
letters_copy = letters.copy()

# 2 - deep copy
import copy
matrix_copy = copy.deepcopy(matrix)

# 
original = [
    ['a', 'b'],
    ['c', 'd'],
]

# assignment
copy1 = original
print("Same Object?", original is copy1)

# Shallow copy
copy2 = original.copy()
print("Same Object?", original is copy2)
print("Shared Lists?", original[0] is copy2[0])

# Deep Copy
copy3 = copy.deepcopy(original)
print("Same Object?", original is copy3)
print("Shared Lists?", original[0] is copy3[0])

### How to combine Data
combine = original + copy1
print(combine)
# extend - does not create a new list, it expands the original one
print(original.extend(copy1))
# comb = list(zip(original, copy1))

# ITERATION
# iterable - an object that can be iterated over
# iterator - an object that keeps track of where we are in the iterable
letters = ['a', 'b', 'c']
new_list = []
# 1 - for loops
for l in letters:
    new_list.append(l.upper())
    print(new_list)

# 2 - enumerate - returns both the index and the value
print(list(enumerate(letters, start = 1)))
for index, value in enumerate(letters):
    print(index, value)

# zip - iterating two list same time
for l, n in zip(letters, new_list):
    print(l, n)

# map - 
print(list(map(str.upper, letters)))

# filter
letters = ['a', '', 'b', None]
print(list(filter(None, letters)))

### Lambda - anonymous functions
multiple = lambda x: x*2
print(multiple(2)) # 4

add = lambda x, y: x + y
print(add(2 , 3))

check = lambda i : i in "python"
print(check('z'))

# Lambda + map
prices = ["$9.99", '$5.8']
# data transformation, put it in lambda, map the function to iterator to manipulate data
print(list(map(lambda p: float(p.replace('$', '')), prices)))

## List comprehension
domains = ['www.google.com', 'www.yahoo.com', 'openai.com', "host", 'WWW.DATA.COM']

cleaned = [
    # transformation
    d.lower().replace('www.', '')
    # for loop
    for d in domains
    # filtering
    if '.' in d
]

print(cleaned)
# set - unique - {10, 20, 17}
# dict - key value pairs - {a: 10, b:20}

