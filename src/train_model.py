import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

# Make sure models folder exists
os.makedirs("models", exist_ok=True)

# Load dataset
try:
    df = pd.read_csv("data/creditcard.csv")
except FileNotFoundError:
    print("❌ Error: 'data/creditcard.csv' not found!")
    exit(1)

# Features and labels
X = df.drop("Class", axis=1)
y = df["Class"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "models/fraud_model.pkl")

print("✅ Model trained and saved to models/fraud_model.pkl")