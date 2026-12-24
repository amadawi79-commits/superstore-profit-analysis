import streamlit as st
import pandas as pd
import joblib

model = joblib.load('churn_model.pkl')
columns = joblib.load('columns.pkl')

st.title("Bank Customer Churn Prediction")

credit = st.number_input("Credit Score", 300, 850, 600)
age = st.slider("Age", 18, 100, 40)
tenure = st.slider("Tenure", 0, 10, 5)
balance = st.number_input("Balance", min_value=0.0)
products = st.slider("Number of Products", 1, 4, 1)
card = st.selectbox("Has Credit Card", [0, 1])
active = st.selectbox("Active Member", [0, 1])
salary = st.number_input("Estimated Salary", min_value=0.0)
country = st.selectbox("Country", ["France", "Germany", "Spain"])
gender = st.selectbox("Gender", ["Female", "Male"])

if st.button("Predict"):
    data = pd.DataFrame([{
        'CreditScore': credit,
        'Age': age,
        'Tenure': tenure,
        'Balance': balance,
        'NumOfProducts': products,
        'HasCrCard': card,
        'IsActiveMember': active,
        'EstimatedSalary': salary,
        'Geography_Germany': int(country == "Germany"),
        'Geography_Spain': int(country == "Spain"),
        'Gender_Male': int(gender == "Male")
    }])

    data = data[columns]
    probability = model.predict_proba(data)[0, 1]

    st.metric("Churn Probability", f"{probability:.2%}")

    if probability >= 0.25:
        st.warning("High Risk of Churn")
    else:
        st.success("Low Risk of Churn")
