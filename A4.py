tasks = []
completed = []
def add_task():
    task = input("Enter a task: ").strip()
    if task:
        tasks.append(task)
        print("Task added successfully!")
    else:
        print("Task cannot be empty.")
def remove_task():
    task = input("Enter the task to remove: ").strip()
    if task in tasks:
        tasks.remove(task)
        print("Task removed successfully!")
    else:
        print("Task not found in pending tasks.")
def mark_done():
    task = input("Enter the completed task: ").strip()
    if task in tasks:
        tasks.remove(task)
        completed.append(task)
        print("Great! Task completed.")
    else:
        print("Task not found in pending tasks.")
def show_tasks():
    print("\n--- PENDING TASKS ---")
    if tasks:
        for number, task in enumerate(tasks, start=1):
            print(number, ".", task)
    else:
        print("No pending tasks.")
    print("\n--- COMPLETED TASKS ---")
    if completed:
        for number, task in enumerate(completed, start=1):
            print(number, ".", task)
    else:
        print("No completed tasks yet.")
def find_unique_words():
    sentence = input("Enter a sentence: ").strip()
    words = sentence.lower().split()
    unique_words = sorted(set(words))
    print("\nUnique words:", ", ".join(unique_words))
    print("Total unique words:", len(unique_words))
while True:
    print("\n===== MY TO-DO MANAGER =====")
    print("1. Add a task")
    print("2. Remove a task")
    print("3. Mark a task as completed")
    print("4. View all tasks")
    print("5. Find unique words")
    print("6. Exit")
    choice = input("Choose an option (1-6): ").strip()
    if choice == "1":
        add_task()
    elif choice == "2":
        remove_task()
    elif choice == "3":
        mark_done()
    elif choice == "4":
        show_tasks()
    elif choice == "5":
        find_unique_words()
    elif choice == "6":
        print("Thank you for using My To-Do Manager!")
        break
    else:
        print("Invalid choice. Please select between 1 and 6.")