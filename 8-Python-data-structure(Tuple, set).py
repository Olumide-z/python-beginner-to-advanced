
# Tuple - an ordered collection that cannot be changed after creation- (10, 20, 15)
my_tuple = (10, 20, 15, 10)

print(my_tuple) #Ordered #Allows Duplicates
print(my_tuple[0]) #Accessing Tuple - allow indexing

# usecase - storing related information that should not change, like coordinates or database records

#### set - an unordered collection that does not allow duplicates, it is unique - {10, 20, 15}
my_set = {10, 20, 15, 22, 10}  # Duplicates are automatically removed
print(my_set) # Unordered # No Duplicates
# print(my_set[0]) # Accessing Set - does not allow indexing
print(my_set.remove(10)) # Removing an item from the set

# adding item to set
my_set.add(100)
print(my_set)
# updating set - we can update a set with another set or iterable
my_set.update({200, 300})
print(my_set)
# removing item from set
my_set.remove(200)
print(my_set)
# discard - remove an item from the set, if the item does not exist, it will not raise an error
my_set.discard(400)

# #### Set Operations
# union - combine two sets, removing duplicates
a = {1, 2, 3}
b = {3, 4, 5}
a.union(b) # {1, 2, 3, 4, 5}
a | b # {1, 2, 3, 4, 5}
# intersection - get the common elements between two sets
a.intersection(b) # {3}
a & b # {3}
# difference - get the elements that are in one set but not in the other
a.difference(b) # {1, 2}
a - b # {1, 2}
# symmetric difference - get the elements that are in either set but not in both
a.symmetric_difference(b) # {1, 2, 4, 5}
a ^ b # {1, 2, 4, 5}

# is subset - check if one set is a subset of another
a.issubset(b) # False
# is superset - check if one set is a superset of another
a.issuperset(b) # False
# is disjoint - check if two sets have no elements in common
a.isdisjoint(b) # False