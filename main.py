import sys
from database_manager import DatabaseManager
from LibrarySystem import LibrarySystem

def print_menu():
    print("\n--- Library Management System ---")
    print("1. View All Books")
    print("2. Register User")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Exit")

def main():
    db = DatabaseManager()
    if not db.connection:
        print("Could not connect to database. Please check your credentials in database_manager.py")
        sys.exit(1)
        
    library = LibrarySystem(db)

    while True:
        print_menu()
        choice = input("Enter your choice: ")

        if choice == '1':
            books = library.get_all_books()
            if not books:
                print("No books found in the library.")
            for book in books:
                print(book)

        elif choice == '2':
            username = input("Enter username: ")
            email = input("Enter email: ")
            library.register_user(username, email)

        elif choice == '3':
            try:
                book_id = int(input("Enter Book ID: "))
                user_id = int(input("Enter User ID: "))
                library.borrow_book(book_id, user_id)
            except ValueError:
                print("Invalid ID. Please enter a number.")

        elif choice == '4':
            try:
                book_id = int(input("Enter Book ID to return: "))
                library.return_book(book_id)
            except ValueError:
                print("Invalid ID. Please enter a number.")

        elif choice == '5':
            db.close()
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
