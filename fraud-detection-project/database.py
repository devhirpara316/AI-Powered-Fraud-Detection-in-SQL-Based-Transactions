import sqlite3

# Function to create a connection to the database
def create_connection():
    conn = sqlite3.connect('transactions.db')
    return conn

# Function to create the Transactions table if it doesn't exist
def create_table():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Transactions (
            Transaction_ID INTEGER PRIMARY KEY,
            Amount REAL,
            Date TEXT,
            Payment_Method TEXT,
            User_ID TEXT,
            Is_Fraudulent INTEGER
        );
    ''')
    conn.commit()
    conn.close()
    print("Table created successfully!")

# Function to insert sample transaction data
def insert_sample_data():
    transactions = [
        (100, '2023-01-01', 'Credit Card', '001', 0),
        (200, '2023-01-02', 'PayPal', '002', 1),  # Fraudulent transaction
        (50, '2023-01-03', 'Credit Card', '003', 0),
        (5000, '2023-01-04', 'Credit Card', '004', 1),  # Fraudulent transaction
    ]
    conn = create_connection()
    cursor = conn.cursor()
    cursor.executemany('''
        INSERT INTO Transactions (Amount, Date, Payment_Method, User_ID, Is_Fraudulent)
        VALUES (?, ?, ?, ?, ?)
    ''', transactions)
    conn.commit()
    conn.close()
    print("Sample data inserted successfully!")
