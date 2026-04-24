from datetime import datetime
from models import Book, User, Loan

class LibrarySystem:
    def __init__(self, db_manager):
        """Pass the DatabaseManager instance to handle storage."""
        self.db = db_manager

    def get_all_books(self):
        """Retrieves all books and converts them into Book objects."""
        query = "SELECT * FROM books"
        rows = self.db.fetch_data(query)
        return [Book.from_db(row) for row in rows]

    def register_user(self, username, email):
        """Adds a new member to the database."""
        query = "INSERT INTO users (username, email) VALUES (%s, %s)"
        self.db.execute_query(query, (username, email))
        print(f"User '{username}' registered successfully.")

    def borrow_book(self, book_id, user_id):
        """
        The 'Transaction' logic:
        1. Check if the book is 'Available'.
        2. Create a Transaction entry.
        3. Update the book's status to 'Borrowed'.
        """
        # Check if book is available
        book_data = self.db.fetch_data("SELECT status FROM books WHERE id = %s", (book_id,))
        if not book_data or book_data[0]['status'] != 'Available':
            print("Book is not available for borrowing.")
            return False

        # SQL for the transaction (loan)
        loan_query = """
            INSERT INTO transaction (books_id, users_id, borrow_date) 
            VALUES (%s, %s, %s)
        """
        
        # SQL for the book status
        status_query = "UPDATE books SET status = 'Borrowed' WHERE id = %s"

        try:
            self.db.execute_query(loan_query, (book_id, user_id, datetime.now()))
            self.db.execute_query(status_query, (book_id,))
            print(f"Book ID {book_id} borrowed by User ID {user_id}.")
            return True
        except Exception as e:
            print(f"Transaction failed: {e}")
            return False

    def return_book(self, book_id):
        """
        Logic to end a loan:
        1. Update the loan record with a return_date.
        2. Set the book status back to 'Available'.
        """
        # Find the active loan for this book_id
        loan_query = "SELECT loan_id FROM transaction WHERE books_id = %s AND return_date IS NULL"
        loans = self.db.fetch_data(loan_query, (book_id,))
        
        if not loans:
            print("No active loan found for this book.")
            return False

        loan_id = loans[0]['loan_id']
        
        # Update return_date
        update_loan = "UPDATE transaction SET return_date = %s WHERE loan_id = %s"
        self.db.execute_query(update_loan, (datetime.now(), loan_id))
        
        # Update book status
        update_book = "UPDATE books SET status = 'Available' WHERE id = %s"
        self.db.execute_query(update_book, (book_id,))
        
        print(f"Book ID {book_id} returned successfully.")
        return True
