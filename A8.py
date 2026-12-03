import json
import os
FILE = "library.json"
def load_books():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []
def save_books():
    with open(FILE, "w") as f:
        json.dump(books, f, indent=4)
def add_book():
    book_id = input("Enter book ID: ")
    for book in books:
        if book["id"] == book_id:
            print("Book ID already exists!")
            return
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    books.append({"id": book_id, "title": title, "author": author})
    save_books()
    print("Book added successfully!")
def view_books():
    if not books:
        print("No books available.")
    else:
        for book in books:
            print("\nID:", book["id"])
            print("Title:", book["title"])
            print("Author:", book["author"])
def search_book():
    book_id = input("Enter book ID: ")
    for book in books:
        if book["id"] == book_id:
            print("Book found:", book)
            return

    print("Book not found.")
def delete_book():
    book_id = input("Enter book ID to delete: ")
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            save_books()
            print("Book deleted successfully!")
            return
    print("Book not found.")
books = load_books()
while True:
    print("\n===== LIBRARY MANAGEMENT =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        delete_book()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")