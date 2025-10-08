import streamlit as st
import pandas as pd
import joblib

# ---- Page Config ----
st.set_page_config(
    page_title="Loan Prediction Dashboard",
    page_icon="🏦",
    layout="wide"
)

# ---- Title ----
st.markdown("""
    <div style="text-align:center">
        <h1>🏦 Loan Approval Prediction System</h1>
        <p style="font-size:16px">Enter applicant details in the sidebar and get loan approval prediction</p>
    </div>
""", unsafe_allow_html=True)

# ---- Load Model ----
model = joblib.load("model.pkl")

# ---- Sidebar Inputs ----
st.sidebar.header("👤 Applicant Details")
loan_id = st.sidebar.number_input("Loan ID", value=100)
gender = st.sidebar.radio("Gender", ["Male","Female"])
married = st.sidebar.radio("Married", ["Yes","No"])
dependents = st.sidebar.slider("Dependents", 0, 5, 0)
education = st.sidebar.radio("Education", ["Graduate","Not Graduate"])
self_employed = st.sidebar.radio("Self Employed", ["Yes","No"])
applicant_income = st.sidebar.number_input("Applicant Income", min_value=0, value=5000)
coapplicant_income = st.sidebar.number_input("Coapplicant Income", min_value=0, value=0)
loan_amount = st.sidebar.number_input("Loan Amount", min_value=0, value=100)
loan_amount_term = st.sidebar.number_input("Loan Term (Months)", min_value=12, max_value=480, value=360)
credit_history = st.sidebar.radio("Credit History", ["Good","Bad"])
property_area = st.sidebar.selectbox("Property Area", ["Urban","Semiurban","Rural"])
debt_income_ratio = st.sidebar.slider("Debt to Income Ratio", 0.0, 1.0, 0.03, 0.001)

# ---- Map inputs to model format ----
gender_map = {"Male":1, "Female":0}
married_map = {"Yes":1, "No":0}
education_map = {"Graduate":1, "Not Graduate":0}
self_employed_map = {"Yes":1, "No":0}
credit_map = {"Good":1.0, "Bad":0.0}
property_map = {"Urban":1, "Semiurban":2, "Rural":0}

input_data = pd.DataFrame([{
    "Loan_ID": loan_id,
    "Gender": gender_map[gender],
    "Married": married_map[married],
    "Dependents": dependents,
    "Education": education_map[education],
    "Self_Employed": self_employed_map[self_employed],
    "ApplicantIncome": applicant_income,
    "CoapplicantIncome": coapplicant_income,
    "LoanAmount": loan_amount,
    "Loan_Amount_Term": loan_amount_term,
    "Credit_History": credit_map[credit_history],
    "Property_Area": property_map[property_area],
    "Debt_Income_Ratio": debt_income_ratio
}])

# ---- Predict Button ----
if st.button("💰 Predict Loan Status"):
    prediction = model.predict(input_data)[0]
    result = "Approved" if prediction == 1 else "Rejected"

    # ---- Display Result ----
    if result == "Approved":
        st.markdown(f"""
        <div style="background-color:#d4edda;padding:20px;border-radius:10px">
            <h2 style="color:#155724;text-align:center">✅ Loan Status: {result}</h2>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div style="background-color:#f8d7da;padding:20px;border-radius:10px">
            <h2 style="color:#721c24;text-align:center">❌ Loan Status: {result}</h2>
        </div>
        """, unsafe_allow_html=True)










