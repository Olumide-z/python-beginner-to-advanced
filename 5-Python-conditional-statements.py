score = 90
submitted_project = False

if score >= 90 and submitted_project:
    print("A+")
elif score >= 90 and not submitted_project:
    print("A")
elif score <= 80:
    print("C")
else:
    print('B')


# Terniary operators
print("A" if score >= 90 else 'B' if score >=80 else "F")

# match operators
# can only be used when we are matching values, so we cannot use logical operators like > etc
country = "India"

match country:
    case "United States":
        print("US")
    case "India":
        print("IN")
    case "Egypt":
        print("EG")
    case _: 
        print("Unknown country")