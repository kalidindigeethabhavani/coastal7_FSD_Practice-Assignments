students = {}
def add_student():
    name = input("Enter student name: ").strip()
    if not name:
        print("Student name cannot be empty.")
        return
    if name in students:
        print("Student already exists.")
        return
    marks = []
    for i in range(1, 4):
        try:
            mark = float(input(f"Enter marks for subject {i}: "))
            if mark < 0 or mark > 100:
                print("Marks should be between 0 and 100.")
                return
            marks.append(mark)
        except ValueError:
            print("Please enter valid numbers.")
            return
    students[name] = marks
    print("Student record added successfully!")
def display_students():
    if not students:
        print("No student records found.")
        return
    print("\n--- STUDENT DETAILS ---")
    for name, marks in students.items():
        total = sum(marks)
        average = total / len(marks)
        print("\nName:", name)
        print("Subject Marks:", marks)
        print("Total Marks:", total)
        print("Average Marks:", round(average, 2))
def calculate_average():
    if not students:
        print("No student records available.")
        return
    total_marks = sum(sum(marks) for marks in students.values())
    total_subjects = sum(len(marks) for marks in students.values())
    average = total_marks / total_subjects
    print("Class Average:", round(average, 2))
def find_topper():
    if not students:
        print("No student records available.")
        return
    topper = max(students, key=lambda name: sum(students[name]))
    print("Class Topper:", topper)
    print("Total Marks:", sum(students[topper]))
def grade_distribution():
    if not students:
        print("No student records available.")
        return
    grades = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
    for marks in students.values():
        average = sum(marks) / len(marks)
        if average >= 90:
            grades["A"] += 1
        elif average >= 75:
            grades["B"] += 1
        elif average >= 60:
            grades["C"] += 1
        elif average >= 40:
            grades["D"] += 1
        else:
            grades["F"] += 1
    print("\n--- GRADE DISTRIBUTION ---")
    for grade, count in grades.items():
        print("Grade", grade, ":", count, "student(s)")
while True:
    print("\n===== STUDENT MARKS REGISTER =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Calculate Class Average")
    print("4. Find Class Topper")
    print("5. Grade Distribution")
    print("6. Exit")
    choice = input("Enter your choice: ").strip()
    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        calculate_average()
    elif choice == "4":
        find_topper()
    elif choice == "5":
        grade_distribution()
    elif choice == "6":
        print("Thank you for using Student Marks Register!")
        break
    else:
        print("Invalid choice. Please select from 1 to 6.")