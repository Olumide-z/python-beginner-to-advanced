######## Boolean
# bool() - convert value to True or False
print(bool(123))
print(bool())

# any and all 
email = ''
phone = '091029'
username = 'emrys'

# 
print(any([email, phone, username])) #True
print(all([email, phone, username]))  #False

# isintance is for checking the data type
print(isinstance(123, int)) #True
print(isinstance(True, str)) #False

####### Comparison operators
print(10 == 10)
print(10 != 10)
print(7 > 3)
print(7 >= 3)
print(7 < 3)
print(7 <= 3)
# strings can be compared too
print("a" == "b") #False
# comparison chaining
print(1 < 3 < 6)

# is age between 18 and 30
age = 20
print(18 <= age <= 30) #True

####### Logical operators (and | or)
print(3 < 1 and 5 == 5)
print(3 > 1 or 5 == 3)

# not operator
print(not 3 > 2) #False
print(not not False) #False

# and operator have more priority ahead of or, except we use the or in the parathensis
# example - allow access only if user is logged in
# or they are a guest
#  but they must not be banned
is_logged_in = True
is_guest = False
is_banned = True

print((is_logged_in or is_guest) and not is_banned)

# in operator
print('a' in "data")

domain = "gmail.com"
banned_domains = ["spam.com", "fake.org"]
print(domain not in banned_domains)

# is operator
# check if email exist and it is not empty
email = None
print(email != None and email != "") #False

# best practices - it is better to use is not for None
print(email is not None and email != '') #False

# Practices
# 1. check if a user name is not empty and the age is greater than or equal to 18
user = "James"
age = 18
print((user is not None and user != '') and age >= 18)

# 2. check if the password is at least 8 char long and does not contain spaces
password = "password132"
print(len(password) >= 8 and " " not in password)

# 3. check if a user email is not empty, contains '@' and end with .com
email = 'emrys@gmail.com'
print(email is not None and email != '' and '@' in email and email.endswith(".com"))

# 4. check if a username is a string, is not None, and is longer than 5 char
username = "Olumi"
print(isinstance(username, str) and username is not None and len(username) <= 5)

# 5. check if user is either an admin or a moderator, and either they are not banned or they have verified their email
is_admin = True
is_moderator = False
is_banned = True
is_verified = False

print((is_admin or is_moderator) and (is_banned or is_verified))