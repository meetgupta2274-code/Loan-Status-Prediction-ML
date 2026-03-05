import streamlit as st
import numpy as np
import pickle

model = pickle.load(open("models/loan_model.pkl", "rb"))

st.title("Loan Status Prediction System")

gender = st.selectbox("Gender", ["Male", "Female"])
married = st.selectbox("Married", ["Yes", "No"])
dependents = st.number_input("Dependents", 0, 4)
education = st.selectbox("Education", ["Graduate", "Not Graduate"])
self_employed = st.selectbox("Self Employed", ["Yes", "No"])

applicant_income = st.number_input("Applicant Income")
coapplicant_income = st.number_input("Coapplicant Income")
loan_amount = st.number_input("Loan Amount")
loan_term = st.number_input("Loan Amount Term")
credit_history = st.number_input("Credit History")
property_area = st.selectbox("Property Area", ["Rural","Semiurban","Urban"])


# Encoding inputs
gender = 1 if gender=="Male" else 0
married = 1 if married=="Yes" else 0
education = 1 if education=="Graduate" else 0
self_employed = 1 if self_employed=="Yes" else 0

property_area = {"Rural":0,"Semiurban":1,"Urban":2}[property_area]


input_data = (
gender,
married,
dependents,
education,
self_employed,
applicant_income,
coapplicant_income,
loan_amount,
loan_term,
credit_history,
property_area
)

if st.button("Predict Loan Status"):

    input_array = np.asarray(input_data).reshape(1,-1)

    prediction = model.predict(input_array)

    if prediction[0]==1:
        st.success("Loan Approved")
    else:
        st.error("Loan Not Approved")