import sqlite3

# Connect to SQLite database (it will create a new file if not exists)
conn = sqlite3.connect('transactions.db')
cursor = conn.cursor()

# Create a table to store transaction data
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

# Commit and close connection
conn.commit()
conn.close()

print("Database and table created successfully!")


import sqlite3

# Sample data
transactions = [
    (100, '2023-01-01', 'Credit Card', '001', 0),
    (200, '2023-01-02', 'PayPal', '002', 1),  # Fraudulent transaction
    (50, '2023-01-03', 'Credit Card', '003', 0),
    (5000, '2023-01-04', 'Credit Card', '004', 1),  # Fraudulent transaction
]

# Connect to the database
conn = sqlite3.connect('transactions.db')
cursor = conn.cursor()

# Insert sample data
cursor.executemany('''
    INSERT INTO Transactions (Amount, Date, Payment_Method, User_ID, Is_Fraudulent)
    VALUES (?, ?, ?, ?, ?)
''', transactions)

# Commit and close connection
conn.commit()
conn.close()

print("Sample data inserted successfully!")
