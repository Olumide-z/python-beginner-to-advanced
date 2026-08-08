def make_coffee():
    print("Making coffee...")
    print("Adding Milk...")
    return "Coffee is ready!"

make_coffee()

# parameters and arguments
# parameters - names used in function definition that describes what data the function expects to receive
# arguments - values that are passed to the function when it is called
def clean_name(name):
    print(name.strip().lower())

clean_name("   John Doe   ")

def clean_names(firstName, lastName):
    firstName = firstName.strip().lower()
    lastName = lastName.strip().lower()
    print(firstName + " " + lastName)

clean_names("   John   ", "   Doe   ") #Postional arguments
clean_names(lastName="   Doe   ", firstName="   John   ") #Keyword arguments

# postional arguments - values are assigned to parameters based on their position in the function call
# Keyword arguments - values are assigned to parameters based on the parameter name in the function call

# *args - allows a function to accept any number of positional arguments. It collects them into a tuple.
def add_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total

print(add_numbers(1, 2, 3, 4, 5))

# **kwargs - allows a function to accept any number of keyword arguments. It collects them into a dictionary.
def create_user(**kwargs):
    print(kwargs)

create_user(name="John", age=30, email="john@example.com")
create_user(username="johndoe", password="securepassword", is_admin=True)

# return statement - allows a function to send a value back to the caller. If no return statement is used, the function returns None by default.
def clean_name(name):
    if not name:
        return None
    else:
        cleaned = name.strip().lower()
        return cleaned

cleaned_name = clean_name("   John Doe   ")
print(cleaned_name)

# functions by purpose
# 1. Action functions
# store app log messages in a file
def write_log(message):
    with open(r"C:\Users\Olumide.llasanmi\Documents\python-13hr-beginner-course\app.log", "a") as file:
        file.write(message + '\n')

write_log("App Started")