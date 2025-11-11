from database import create_table, insert_sample_data
from data_preprocessing import load_data, preprocess_data, prepare_data
from model import train_model, load_model, predict_fraud

def main():
    # Step 1: Create table and insert sample data
    create_table()
    insert_sample_data()
    
    # Step 2: Load and preprocess data
    data = load_data()
    clean_data = preprocess_data(data)
    X, y = prepare_data(clean_data)
    
    # Step 3: Train the model (if the model is not already saved)
    try:
        model = load_model()
        print("Model loaded successfully!")
    except:
        print("No model found, training a new model...")
        train_model(X, y)
        model = load_model()
    
    # Step 4: Make predictions (Example)
    amount = 1000  # Example transaction amount
    payment_method = 0  # Example payment method (0 = Credit Card, 1 = PayPal)
    prediction = predict_fraud(model, amount, payment_method)
    
    if prediction == 1:
        print("Fraud detected!")
    else:
        print("Transaction is safe.")

if __name__ == "__main__":
    main()
