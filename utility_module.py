def calculate_simple_interest(principal, rate, time):
    interest = (principal * rate * time) / 100
    return interest
def calculate_bill_split(total_bill, people):
    if people <= 0:
        return None
    amount = total_bill / people
    return amount
def display_result(message, value):
    print(message, value)