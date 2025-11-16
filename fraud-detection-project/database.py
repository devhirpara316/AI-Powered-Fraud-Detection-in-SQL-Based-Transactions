import sqlite3

DB_NAME = "transactions.db"


def create_connection():
    """Create a connection to the SQLite database."""
    conn = sqlite3.connect(DB_NAME)
    return conn


def create_table():
    """Create the Transactions table if it doesn't exist."""
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS Transactions (
            Transaction_ID INTEGER PRIMARY KEY,
            Amount REAL,
            Date TEXT,
            Payment_Method TEXT,
            User_ID TEXT,
            Is_Fraudulent INTEGER
        );
        """
    )
    conn.commit()
    conn.close()
    print("Table created successfully!")


def insert_sample_data():
    """Insert some sample transactions (only for testing)."""
    transactions = [
        (100, "2023-01-01", "Credit Card", "001", 0),
        (200, "2023-01-02", "PayPal", "002", 1),   # Fraudulent
        (50, "2023-01-03", "Credit Card", "003", 0),
        (5000, "2023-01-04", "Credit Card", "004", 1),  # Fraudulent
    ]

    conn = create_connection()
    cursor = conn.cursor()
    cursor.executemany(
        """
        INSERT INTO Transactions (Amount, Date, Payment_Method, User_ID, Is_Fraudulent)
        VALUES (?, ?, ?, ?, ?)
        """,
        transactions,
    )
    conn.commit()
    conn.close()
    print("Sample data inserted successfully!")


def insert_user_transaction(amount, date, payment_method, user_id, is_fraudulent):
    """
    Insert a single user-provided transaction into the database.

    amount: float
    date: string like '2025-11-15'
    payment_method: string like 'Credit Card' or 'PayPal'
    user_id: string
    is_fraudulent: 0 or 1
    """
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO Transactions (Amount, Date, Payment_Method, User_ID, Is_Fraudulent)
        VALUES (?, ?, ?, ?, ?)
        """,
        (amount, date, payment_method, user_id, is_fraudulent),
    )
    conn.commit()
    conn.close()
    print("User transaction saved in database!")
