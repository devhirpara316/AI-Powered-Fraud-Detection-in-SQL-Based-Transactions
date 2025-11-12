import pandas as pd
import sqlite3

# Function to load data from the database
def load_data():
    """Load data from the SQLite database."""
    conn = sqlite3.connect('transactions.db')
    data = pd.read_sql_query("SELECT * FROM Transactions", conn)
    conn.close()
    return data

# Function to clean the data
def preprocess_data(data):
    """Preprocess the data by handling missing values and encoding categorical variables."""
    # Convert 'Payment_Method' to numerical values (e.g., 'Credit Card' = 0, 'PayPal' = 1)
    data['Payment_Method'] = data['Payment_Method'].map({'Credit Card': 0, 'PayPal': 1})
    
    # Handle missing values (if any) by removing rows with missing data
    data = data.dropna()
    
    # You can add more cleaning steps here if needed (e.g., removing outliers)
    
    # Return cleaned data
    return data

# Function to prepare the data for model training
def prepare_data(data):
    """Prepare features (X) and target (y) for model training."""
    # Features (X): Amount and Payment_Method
    X = data[['Amount', 'Payment_Method']]
    
    # Target (y): Is_Fraudulent (0 = Safe, 1 = Fraud)
    y = data['Is_Fraudulent']
    
    # Return features and target
    return X, y
