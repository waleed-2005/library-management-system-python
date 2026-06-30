"""
Library Management System (Simple Version)
--------------------------------------------
A small console-based Python project made for my Python Programming Internship task.

What it does:
- Add a book
- Search for a book
- View all books
- Borrow a book
- Return a book

Concepts used: variables, input/output, strings, if-else, loops,
lists, dictionaries, and functions.
"""

# Our "database" - just a list of dictionaries
library = [
    {"title": "Introduction to Python", "author": "John Doe", "available": True},
    {"title": "Python Crash Course", "author": "Eric Matthes", "available": True},
    {"title": "Clean Code", "author": "Robert Martin", "available": False},
]

def add_book():
    title = input("Enter book title: ").strip().title()
    author = input("Enter author name: ").strip().title()

    new_book = {"title": title, "author": author, "available": True}
    library.append(new_book)
    print("\n'" + title + "' by " + author + " has been added.\n")


def search_book():
    keyword = input("Enter a book title to search: ").strip().lower()
    found = False

    for book in library:
        if keyword in book["title"].lower():
            if book["available"]:
                status = "Available"
            else:
                status = "Borrowed"
            print("\nFound:", book["title"], "by", book["author"], "-", status)
            found = True

    if not found:
        print("\nSorry, no book matched that search.")
    print()


def view_all_books():
    if len(library) == 0:
        print("\nThe library is empty right now.\n")
        return

    print("\n----- All Books -----")
    count = 1
    for book in library:
        if book["available"]:
            status = "Available"
        else:
            status = "Borrowed"
        print(count, ".", book["title"], "|", book["author"], "|", status)
        count += 1
    print()


def borrow_book():
    title = input("Enter the title of the book you want to borrow: ").strip().lower()

    for book in library:
        if book["title"].lower() == title:
            if book["available"]:
                book["available"] = False
                print("\nYou have borrowed '" + book["title"] + "'. Enjoy reading!\n")
            else:
                print("\nSorry, this book is already borrowed.\n")
            return

    print("\nBook not found in the library.\n")


def return_book():
    title = input("Enter the title of the book you want to return: ").strip().lower()

    for book in library:
        if book["title"].lower() == title:
            if not book["available"]:
                book["available"] = True
                print("\nThanks for returning '" + book["title"] + "'.\n")
            else:
                print("\nThis book was not borrowed in the first place.\n")
            return

    print("\nBook not found in the library.\n")


def show_menu():
    print("===== Library Management System =====")
    print("1. Add a new book")
    print("2. Search for a book")
    print("3. View all books")
    print("4. Borrow a book")
    print("5. Return a book")
    print("6. Exit")


def main():
    print("Welcome to the Library Management System!\n")

    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_book()
        elif choice == "2":
            search_book()
        elif choice == "3":
            view_all_books()
        elif choice == "4":
            borrow_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            print("\nThank you for using the Library Management System. Goodbye!")
            break
        else:
            print("\nInvalid choice, please enter a number between 1 and 6.\n")


if __name__ == "__main__":
    main()
