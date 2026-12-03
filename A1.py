print("=" * 40)
print("       SMART PERSONAL PROFILE CARD")
print("=" * 40)
name = input("Enter your full name: ")
age = int(input("Enter your age: "))
college = input("Enter your college name: ")
branch = input("Enter your branch: ")
city = input("Enter your city: ")
hobby = input("Enter your favourite hobby: ")
goal = input("Enter your career goal: ")
if age < 18:
    category = "Teenager"
elif age <= 25:
    category = "Young Adult"
elif age <= 59:
    category = "Adult"
else:
    category = "Senior Citizen"
print("\n" + "=" * 40)
print("           MY PROFILE")
print("=" * 40)
print(f"Name          : {name.title()}")
print(f"Age           : {age}")
print(f"Category      : {category}")
print(f"College       : {college}")
print(f"Branch        : {branch.upper()}")
print(f"City          : {city.title()}")
print(f"Hobby         : {hobby.title()}")
print(f"Career Goal   : {goal.title()}")
print("=" * 40)
print("       THANK YOU FOR VISITING!")
print("=" * 40)
while True:
    print("\n===== SMART UNIT CONVERTER =====")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")
    print("3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius")
    print("5. Kilograms to Pounds")
    print("6. Pounds to Kilograms")
    print("7. Exit")
    choice = input("\nEnter your choice (1-7): ")
    if choice == "1":
        value = float(input("Enter kilometers: "))
        result = value * 0.621371
        print(f"Result: {result:.2f} miles")
    elif choice == "2":
        value = float(input("Enter miles: "))
        result = value * 1.60934
        print(f"Result: {result:.2f} kilometers")
    elif choice == "3":
        value = float(input("Enter temperature in Celsius: "))
        result = (value * 9/5) + 32
        print(f"Result: {result:.2f} Fahrenheit")
    elif choice == "4":
        value = float(input("Enter temperature in Fahrenheit: "))
        result = (value - 32) * 5/9
        print(f"Result: {result:.2f} Celsius")
    elif choice == "5":
        value = float(input("Enter weight in kilograms: "))
        result = value * 2.20462
        print(f"Result: {result:.2f} pounds")

    elif choice == "6":
        value = float(input("Enter weight in pounds: "))
        result = value / 2.20462
        print(f"Result: {result:.2f} kilograms")
    elif choice == "7":
        print("Thank you for using Smart Unit Converter!")
        break
    else:
        print("Invalid choice! Please select between 1 and 7.")