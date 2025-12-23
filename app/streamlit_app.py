import streamlit as st
import pandas as pd
import requests

st.title("Credit Card Customer Churn Prediction")

st.write("Enter customer details to predict churn")

# User inputs (simple numeric ones)
Total_Trans_Ct = st.number_input("Total Transaction Count", min_value=0)
Total_Trans_Amt = st.number_input("Total Transaction Amount", min_value=0.0)
Months_Inactive_12_mon = st.number_input("Inactive Months (Last 12 Months)", min_value=0)
Avg_Utilization_Ratio = st.number_input("Average Utilization Ratio", min_value=0.0, max_value=1.0)

if st.button("Predict Churn"):
    input_data = {
        "Total_Trans_Ct": Total_Trans_Ct,
        "Total_Trans_Amt": Total_Trans_Amt,
        "Months_Inactive_12_mon": Months_Inactive_12_mon,
        "Avg_Utilization_Ratio": Avg_Utilization_Ratio
    }

    response = requests.post(
        "http://127.0.0.1:8000/predict",
        json=input_data
    )

    if response.status_code == 200:
        result = response.json()
        st.success(f"Prediction: {result['prediction']}")
        st.info(f"Churn Probability: {result['churn_probability']}")
    else:
        st.error("API error")
