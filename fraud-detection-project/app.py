from database import create_table, insert_sample_data, insert_user_transaction
from data_preprocessing import load_data, preprocess_data, prepare_data
from model import train_model, load_model, predict_fraud


def get_payment_method_code(method_str: str) -> int:
    """Convert text payment method to numeric code used by the model."""
    method_str = method_str.strip().lower()
    if method_str in ["credit card", "card", "cc"]:
        return 0   # same encoding as in preprocess_data
    elif method_str in ["paypal", "pp"]:
        return 1
    else:
        print("Unknown payment method, treating as Credit Card (0).")
        return 0


def main():
    # Step 1: Create table and (first time) insert sample data
    create_table()

    # You can comment this out later to avoid duplicate sample rows
    insert_sample_data()

    # Step 2: Load and preprocess data
    data = load_data()
    clean_data = preprocess_data(data)
    X, y = prepare_data(clean_data)

    # Step 3: Load or train model
    try:
        model = load_model()
        print("Model loaded successfully!")
    except Exception as e:
        print("No model found, training a new model...")
        print(f"Error while loading model: {e}")
        train_model(X, y)
        model = load_model()

    # Step 4: Get user input
    print("\n---- Enter a new transaction ----")
    amount_str = input("Enter transaction amount (e.g., 150.75): ")
    user_id = input("Enter user ID (e.g., U001): ")
    date = input("Enter date (e.g., 2025-11-15): ")
    payment_method_str = input("Enter payment method (Credit Card / PayPal): ")

    # Convert amount to float
    try:
        amount = float(amount_str)
    except ValueError:
        print("Invalid amount, using 0.0")
        amount = 0.0

    payment_method_code = get_payment_method_code(payment_method_str)

    # Step 5: Predict fraud
    prediction = predict_fraud(model, amount, payment_method_code)

    # Step 6: Show result
    if prediction == 1:
        print("\n⚠️  Fraud detected for this transaction!")
    else:
        print("\n✅  Transaction is safe.")

    # Step 7: Save transaction with prediction
    is_fraudulent = int(prediction)
    insert_user_transaction(amount, date, payment_method_str, user_id, is_fraudulent)


if __name__ == "__main__":
    main()
