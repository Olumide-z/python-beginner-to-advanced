######## Types
name = "John"
print(type(name)) # <class 'str'>

age = 30
print(type(age)) # <class 'int'>

# str - built in function, converts any value into string value
print("Your Age is: " + str(age)) # Your Age is: 30

######### Math
password = "123a"
print(len(password)) # 4

text = """ 
Python is easy to learn.
Python is powerful
"""

print(text.count("Python")) # 2

######### Transformations
# replace() - replaces a substring with another substring

price = "1234,56"
print(price.replace("," , ".")) # 1234.56

phone = "123-456-7890"
print(phone.replace("-","")) # 1234567890


price2 = "$1,300.99"
print(price2.replace("$", "").replace(",", "")) # 1300.99

messyNumber = "+49 (176) 123-4567"
print(messyNumber.replace("+", "").replace(" ", "").replace("(", "").replace(")", "").replace("-", ""))

# Joining strings
# plus operator (+) - concatenates two strings
firstName = "John"
lastName = "Doe"
fullName = firstName + " " + lastName
print(fullName) # John Doe

folder = "C:/Users/Olumide"
file = "report.csv"
fullFilePath = folder + "/" + file
print(fullFilePath) # C:/Users/Olumide/report.csv

# f-strings - allows you to embed expressions inside string literals, using curly braces {}
print(f"My name is {firstName}, I am {age} years old")
print(f"2 + 3 {2 + 3}")
print(f"{{This is me}}")

# split strings - Bring strings into smaller values
stamp = "2026-08-20"
print(stamp.split("-"))

csv_file = "1234,Max,USA,1970-10-05,M"
print(csv_file.split(","))

# string repetitions
print("#" * 30)

# Data Extraction - Indexing and Slicing
# In slicing, the end position (index) is not included
# [start: end]
# [start: ]
# [start: end: step] - step is for skipping
# indexing
print(firstName[0])
print(firstName[3])

# slice
date = "2026-09-04"
print(date[0:4]) 
# if you are starting the slice from 0, you can always skip it
print(date[:4])
# extract month
print(date[5:7])
# extract the day 
print(date[8:])
# it is better to use the negative index when slicing from the right
# extract day
print(date[-2:])

######## Cleaning String Values
# removing spaces - lstrip(), rstrip(), strip()
text01 = " Engineering "
print(text01.lstrip()) # remove from left
print(text01.rstrip()) # remove from right
print(text01.strip()) # remove from right and left, not middle

text02 = "###Abc##".strip('#')

# data casing
text = "python PROGRAMMING"
print(text.lower())
print(text.upper())

search = " Email".lower().strip()
data = "email".lower().strip()

print(search == data)

messyString = "968-Maria, ( D@t@ Engineer ) ;; 27y  "

clean_string = messyString.lower().strip().replace('@', "a").replace(';;', "").replace('(', "").replace(')', "")

print(clean_string.strip())
name = clean_string[4:9]
role = clean_string[10:25]
age = clean_string[-3:]

print(f"name: {name} | role: {role} | age: {age}")

####### SEARCHING
phone = "+49-162-1788"
print(phone.startswith('+49'))

email = "olu@gmail.com"
print(email.endswith("gmail.com"))

file = "data_backup.csv"
print(file.endswith('.csv'))

# in operator
print('@' in email)

url = "https://www.test/api/user.com"
print("/api" in url)

# find()
phone2 = "45-162-1278"

print(phone[phone.find("-")+1:])
print(phone2[phone2.find("-")+1:])


####### Validations
country = "USA"
# isalpha - to check if the string has only letters
print(country.isalpha())
# isnumeric -  to check if the strings has only numbers
print(phone.isnumeric())