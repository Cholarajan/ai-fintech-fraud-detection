# AI FinTech Fraud Detection System

A simple **Machine Learning project** that detects fraudulent financial transactions using Python and a Random Forest model.
The project includes **model training, a saved ML model, and an interactive dashboard built with Streamlit**.

---

## 🚀 Project Overview

Financial fraud is a major issue in fintech systems. This project demonstrates a **basic AI-powered fraud detection pipeline**:

1. Train a Machine Learning model on transaction data
2. Save the trained model
3. Use a dashboard to predict fraud in real time

Users can enter transaction details and instantly see whether the transaction is **Legit or Fraud**.

---

## 🧠 Technologies Used

* Python
* Pandas
* Scikit-learn
* Joblib
* Streamlit
* GitHub

---

## 📂 Project Structure

```
ai-fintech-fraud-detection/
│
├── data/
│   └── creditcard.csv
│
├── models/
│   └── fraud_model.pkl
│
├── src/
│   └── train_model.py
│
├── dashboard/
│   └── app.py
│
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```
git clone https://github.com/YOUR_USERNAME/ai-fintech-fraud-detection.git
cd ai-fintech-fraud-detection
```

Install dependencies:

```
pip install pandas scikit-learn joblib streamlit
```

---

## 🧪 Train the Model

Run the training script:

```
python src/train_model.py
```

This will generate the trained model:

```
models/fraud_model.pkl
```

---

## 📊 Run the Dashboard

Start the Streamlit app:

```
streamlit run dashboard/app.py
```

The dashboard will open in your browser.

Example interface:

* Enter **Transaction Amount**
* Select **Time of Transaction**
* Select **Merchant Category**
* Click **Predict**

The system will classify the transaction as:

```
✅ Legit
⚠️ Fraud
```

---

## ☁️ Deployment (AWS)

The project can be deployed on AWS EC2.

Basic steps:

1. Launch an EC2 instance
2. Install Python and Git
3. Clone the repository
4. Install dependencies
5. Run the Streamlit dashboard

```
streamlit run dashboard/app.py --server.port 8501 --server.address 0.0.0.0
```

