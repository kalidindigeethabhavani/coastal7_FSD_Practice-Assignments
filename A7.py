def get_number():
    while True:
        try:
            number = float(input("Enter a number: "))
            return number
        except ValueError:
            print("Invalid input! Please enter a valid number.")
def save_note():
    note = input("Enter your note: ")
    with open("notes.txt", "a") as file:
        file.write(note + "\n")
    print("Note saved successfully!")
def view_notes():
    try:
        with open("notes.txt", "r") as file:
            print("\n===== SAVED NOTES =====")
            print(file.read())
    except FileNotFoundError:
        print("No notes found. Please save a note first.")
while True:
    print("\n===== SAFE INPUT AND NOTES APP =====")
    print("1. Validate Number")
    print("2. Save Note")
    print("3. View Notes")
    print("4. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        number = get_number()
        print("Valid number:", number)
    elif choice == "2":
        save_note()
    elif choice == "3":
        view_notes()
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print("Invalid menu choice!")