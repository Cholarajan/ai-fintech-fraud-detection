import streamlit as st
import joblib
import pandas as pd
import os

st.title("Realtime AI Fraud Detection")

# Load model
model_path = os.path.join(os.path.dirname(__file__), "../models/fraud_model.pkl")
model = joblib.load(model_path)

# User input
amount = st.number_input("Transaction Amount")
time = st.slider("Transaction Time (Hour)", 0, 23)
merchant = st.selectbox("Merchant Category", ["Grocery", "Electronics", "Travel"])

# Encode merchant category
merchant_map = {"Grocery": 1, "Electronics": 2, "Travel": 3}
merchant_encoded = merchant_map[merchant]

if st.button("Predict"):
    sample = pd.DataFrame({"TransactionAmount":[amount],
                           "TimeOfDay":[time],
                           "MerchantCategory":[merchant_encoded]})
    pred = model.predict(sample)
    st.write("⚠️ Fraud" if pred[0]==1 else "✅ Legit")