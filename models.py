from datetime import datetime

class Book:
    def __init__(self, book_id, title, isbn, status='Available', author_id=None):
        self.id = book_id
        self.title = title
        self.isbn = isbn
        self.status = status
        self.author_id = author_id

    @classmethod
    def from_db(cls, data):
        """
        Transforms a dictionary from MySQL into a Book Object.
        """
        return cls(
            book_id=data['id'],
            title=data['title'],
            isbn=data.get('isbn'),
            status=data['status']
        )

    def __str__(self):
        """How the book looks when you print() it in the terminal."""
        status_icon = "✅" if self.status == 'Available' else "❌"
        return f"{status_icon} [{self.id}] {self.title} (ISBN: {self.isbn})"

    def update_status(self, db_manager, new_status):
        """Updates the 'status' in the MySQL table."""
        query = "UPDATE books SET status = %s WHERE id = %s"
        db_manager.execute_query(query, (new_status, self.id))
        self.status = new_status

class User:
    def __init__(self, user_id, username, email):
        self.id = user_id
        self.username = username
        self.email = email

    @classmethod
    def from_db(cls, data):
        return cls(
            user_id=data['id'],
            username=data['username'],
            email=data['email']
        )

    def __repr__(self):
        return f"<User: {self.username}>"
    
class Loan:
    def __init__(self, loan_id, book_id, user_id, borrow_date, return_date=None):
        self.id = loan_id
        self.book_id = book_id
        self.user_id = user_id
        self.borrow_date = borrow_date
        self.return_date = return_date

    @classmethod
    def from_db(cls, data):
        """Maps the 'transaction' table row to a Loan object."""
        return cls(
            loan_id=data['loan_id'],
            book_id=data['books_id'],
            user_id=data['users_id'],
            borrow_date=data['borrow_date'],
            return_date=data.get('return_date')
        )

    def __str__(self):
        status = "Returned" if self.return_date else "Active"
        return f"Loan ID: {self.id} | Book ID: {self.book_id} | Status: {status}"
    
class Library:
    def __init__(self, db_manager):
        self.db = db_manager

    def find_book_by_title(self, title):
        """
        Uses the db_manager to search and returns a list of Book objects.
        """
        query = "SELECT * FROM books WHERE title LIKE %s"
        results = self.db.fetch_data(query, (f"%{title}%",))
        return [Book.from_db(row) for row in results]

    def issue_book(self, book_id, user_id):
        """
        1. Check if book is available.
        2. Create a Loan record.
        3. Update Book status to 'Borrowed'.
        """
        # Check availability
        book_data = self.db.fetch_data("SELECT status FROM books WHERE id = %s", (book_id,))
        if not book_data or book_data[0]['status'] != 'Available':
            print("Book is not available for borrowing.")
            return False

        # Create loan (transaction table)
        loan_query = "INSERT INTO transaction (books_id, users_id, borrow_date) VALUES (%s, %s, %s)"
        self.db.execute_query(loan_query, (book_id, user_id, datetime.now()))

        # Update book status
        update_query = "UPDATE books SET status = 'Borrowed' WHERE id = %s"
        self.db.execute_query(update_query, (book_id,))
        
        print(f"Book {book_id} issued to user {user_id}.")
        return True
