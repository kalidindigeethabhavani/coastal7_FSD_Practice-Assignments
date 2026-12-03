import utility_module
def interest_calculator():
    print("\n===== INTEREST CALCULATOR =====")
    principal = float(input("Enter principal amount: "))
    rate = float(input("Enter interest rate: "))
    time = float(input("Enter time in years: "))
    interest = utility_module.calculate_simple_interest(
        principal, rate, time
    )
    utility_module.display_result(
        "Simple Interest:", interest
    )
def bill_splitter():
    print("\n===== BILL SPLITTER =====")
    bill = float(input("Enter total bill: "))
    people = int(input("Enter number of people: "))
    amount = utility_module.calculate_bill_split(
        bill, people
    )
    if amount is None:
        print("Number of people must be greater than zero.")
    else:
        utility_module.display_result(
            "Each person should pay:", amount
        )
while True:
    print("\n1. Interest Calculator")
    print("2. Bill Splitter")
    print("3. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        interest_calculator()
    elif choice == "2":
        bill_splitter()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")