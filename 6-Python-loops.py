##### FOR LOOP
items = [1,2,3,4,5]

for item in items:
    print(f"Round: {item}")

stringValue = 'Python'

for string in stringValue:
    print(f"{string}")

# range
for item in range(5):
    print(f"Round: {item}")

# range (start, stop, step)
for item in range(1, 6):
    print(f"Round: {item}")

for item in range(1, 10, 2):
    print(f"Round: {item}")

scores = [1, 2, 5, 8]
total = 0

for score in scores:
    total += score
    print(f"Score: {total}")

files = [' Report.csv ', 'DATA.csv', ' final.TXT ']

for file in files:
    file = file.strip().lower().replace('txt', 'csv')
    print(f"Processing {file}")

# print 7 times table from 1 to 10 
number = 7

for item in range(1, 11):
    itemMultiplication = number * item
    print (f"{number} * {item} = {itemMultiplication}")

# print a left aligned pyramid of stars with 6 rows
for star in range(1, 7):
    stars = '*' * star
    print(stars)


# ###### BREAK STATEMENT
# the break statement is used to stop the loop immediately
names = ['John', 'maria', '', 'james']

for name in names:
    if name == "":
        print('Empty value detected!')
        break
    print(f"Name = {name}")

###### Continue Statement
# it skips one loop cycle without stoppint the loop
for name in names:
    if name == "":
        print('Empty value detected!')
        continue
    print(f"Name = {name}")

##### PASS STATEMENT
# it is for prearing for the next step
for name in names:
    if name == "":
        pass #todo: Handle empty value
    print(f"Name = {name}")

# skip weekends
days = ['Mon', 'Sun', 'Wed', 'Tue']
weekends = ['Sat', 'Sun']

for day in days:
    if day in weekends:
        continue
    print(f'workday: {day}')
# 
emails = [
    'data@gmail.com',
    'DROP TABLE USERS'
    'test@gmail.com'
]

for email in emails:
    if ';' in email:
        print('SQL Injection: Hacker Attack')
        break
    print(f'processing email: {email}')

# break is used mostly in critical risk - cost, security, integrity
# continue is used in medium risk  bad rows, empty files/data, etc
# pass - do nothing, just a planning placeholder

##### else in loop
# Runs a block of code only if the loop finishes naturally
# use else with loops only when there is a break
items = [1, 3, 4, 7]
for i in items:
    if i % 2 == 0:
        print("Even number found:", i)
        break
    else:
        print("All numbers are odd")
# 
names = ['John', 'maria', None, 'james']

for name in names:
    if name is None:
        print('Found a missing name')
        break
    else: 
        print("All names are avaliable")

# 
files = ['Report.csv ', 'DATA.csv', 'final.TXT ']
for file in files:
    if not file.strip().endswith('.csv'):
        print(f'{file} is not a Csv')
        break
    else:
        print('All files are Csv')

# check whether any filename appears more than once
file_list = [
    'report.csv',
    'data.xlsx',
    'summary.docx',
    'report.csv',
    'data.csv'
]

for file in file_list:
    if file_list.count(file) > 1:
        print('Duplicate found', file)
        break
    else:
        print('No duplicate found')

#### Nested for loop
for x in range(3): #outer loop
    for y in range(2): #inner loop
        print(f"({x}, {y})")

# use cases
# 1 - for crossing data, that is i want to see all possible combinations of the lists
colors = ['red', 'blue', 'green']
sizes = ['L', 'M', 'S']

for color in colors:
    for size in sizes:
        print(f"{color} - Size {size}")

# 2 - Navigating hierarchy
years = [2020, 2021, 2022]
months = ['Jan', 'Feb', 'Mar']
days = range(1, 9)

for y in years:
    for m in months:
        for d in days:
            print(f'report_{y}_{m}_{d}.csv')

#################### WHILE LOOP
# while loop we are looping over something unknown that could change anytime
# for loop we are looping over something known

# 1 - While condition
count = 1 #initialization

while count <= 5: #condition
    print(count)
    count += 2 #update

# 
answer = ""
while answer != "yes":
    answer = input("Do you agree? (yes/no):")
print("Thank you")

# 2 - While True
while True:
    answer = input("Do you agree? (yes/no):")
    if answer == 'yes':
        break
print("Thank you")

# for loop                              # while loop
# loop over a fixed sequence            # loop while a condition is True
# predefined condition                  # your condition
# we know the number of iteration       # number of iteration is unknown

# 3 attempts only
attempts = 0
while attempts < 3:
    answer = input("Do you agree? (yes/no):")
    if answer == 'yes':
        print('Glad we are on the same page')
        break
    attempts += 1
else:
    print("3 strikes, you are out")
