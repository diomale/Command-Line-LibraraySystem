import mysql.connector
from mysql.connector import Error

class DatabaseManager:
    def __init__(self):
        """Initialize the connection parameters and establish the bridge."""
        self.host = "localhost"
        self.user = "root"
        self.password = "n01ce0225*"  # Replace with your actual password
        self.database = "cli_schema"
        self.connection = None

        self.connect()

    def connect(self):
        """The 'Handshake' logic."""
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            if self.connection.is_connected():
                print("Successfully connected to the library database.")
        except Error as e:
            print(f"Error while connecting to MySQL: {e}")
            self.connection = None

    def execute_query(self, query, params=None):
        """
        A general method to run INSERT, UPDATE, or DELETE.
        'params' should be a tuple to prevent SQL Injection.
        """
        cursor = self.connection.cursor()
        try:
            cursor.execute(query, params or ())
            self.connection.commit()
            return cursor.rowcount
        except Error as e:
            print(f"Query failed: {e}")
            self.connection.rollback()
            return 0
        finally:
            cursor.close()

    def fetch_data(self, query, params=None):
        """
        A general method to run SELECT statements.
        """
        # Pro-Tip: Use dictionary=True in the cursor for easier OOP mapping
        cursor = self.connection.cursor(dictionary=True)
        try:
            cursor.execute(query, params or ())
            return cursor.fetchall()
        except Error as e:
            print(f"Fetch failed: {e}")
            return []
        finally:
            cursor.close()

    def close(self):
        """Shut the library doors."""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("MySQL connection closed.")

# --- Test the connection ---
if __name__ == "__main__":
    db = DatabaseManager()
    db.close()