from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib

# Function to train the machine learning model
def train_model(X, y):
    # Split the data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
    
    # Initialize the model
    model = LogisticRegression()
    
    # Train the model
    model.fit(X_train, y_train)
    
    # Make predictions
    y_pred = model.predict(X_test)
    
    # Evaluate the model
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Model Accuracy: {accuracy * 100:.2f}%")
    
    # Save the trained model
    joblib.dump(model, 'fraud_detection_model.pkl')
    print("Model saved as 'fraud_detection_model.pkl'.")

# Function to load the trained model
def load_model():
    return joblib.load('fraud_detection_model.pkl')

# Function to predict fraud in a new transaction
def predict_fraud(model, amount, payment_method):
    prediction = model.predict([[amount, payment_method]])
    return prediction[0]  # 0 = Safe, 1 = Fraud
