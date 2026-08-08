# Dictionaries - key value pairs
# dict = {key: value, key: value}

my_dict = {"name": "John", "age": 30, "city": "New York"}

print(my_dict) # Unordered # No Duplicates in keys
print(my_dict["name"]) # Accessing Dictionary - allow indexing by key, does not allow indexing by position
my_dict["age"] = 31 # Changing value of a key - they are mutable
my_dict["country"] = "USA" # Adding a new key-value pair
print(my_dict)

# # Dictionary Methods
# Accessing values
print(my_dict.get("name")) # returns None if key does not exist
print(my_dict.get("name", "Key not found")) # returns default value if key does not exist

# checks
print("name" in my_dict) # True
print("gender" not in my_dict)  # True

# view objects and values
print(my_dict.keys()) # returns a view object of keys
print(my_dict.values()) # returns a view object of values

# items - returns a view object of key-value pairs - list of tuples
print(my_dict.items())

# looping through dictionary
for key, value in my_dict.items():
    print(key, value)

# Add, remove and update items
my_dict["gender"] = "Male" # Adding a new key-value pair
my_dict["occupation"] = "Engineer" # Adding a new key-value pair
my_dict.update({"age": 32, "city": "Los Angeles"}) # Updating existing key-value pairs

my_dict.pop("country", "Not Found") # Removing a key-value pair
print(my_dict)

# Creation
user = {
    "id": None,
    "name": None,
    "age": None,
}

# fromKeys() -build a new dict where all keys have the same value
user = dict.fromkeys(["id", "name", "age"], 0)
print(user)