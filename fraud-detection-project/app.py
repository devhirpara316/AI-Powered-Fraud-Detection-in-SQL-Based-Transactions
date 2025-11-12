from database import create_table, insert_sample_data
from data_preprocessing import load_data, preprocess_data, prepare_data
from model import train_model, load_model, predict_fraud

def main():
    # Step 1: Create table and insert sample data
    create_table()  # Create the database table
    insert_sample_data()  # Insert sample transaction data
    
    # Step 2: Load and preprocess data
    data = load_data()  # Load data from the database
    clean_data = preprocess_data(data)  # Clean the data
    X, y = prepare_data(clean_data)  # Prepare features (X) and target (y)
    
    # Step 3: Train the model if the model is not already saved
    try:
        model = load_model()  # Try to load the existing model
        print("Model loaded successfully!")
    except Exception as e:
        print("No model found, training a new model...")
        print(f"Error: {e}")
        train_model(X, y)  # Train the model using the prepared data
        model = load_model()  # Load the newly trained model
    
    # Step 4: Make predictions on a new transaction (Example)
    amount = 1000  # Example transaction amount
    payment_method = 0  # Example payment method (0 = Credit Card, 1 = PayPal)
    prediction = predict_fraud(model, amount, payment_method)  # Predict if the transaction is fraud or not
    
    # Step 5: Output the prediction result
    if prediction == 1:
        print("Fraud detected!")
    else:
        print("Transaction is safe.")

if __name__ == "__main__":
    main()
