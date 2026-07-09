import streamlit as st
import pandas as pd
import sqlite3
import joblib
import numpy as np
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Step 1: Page configuration
st.set_page_config(page_title="Telecom Churn Analytics", layout="wide")

# Step 2: Load data from SQLite
conn = sqlite3.connect("telecom_churn.db")
df = pd.read_sql("SELECT * FROM customers", conn)
conn.close()

# Step 3: Page title and description
st.title("📊 AI-Powered Telecom Churn Analytics")
st.markdown("An end-to-end analytics platform to understand, predict, and explain customer churn.")

# Step 4: Basic KPIs
total_customers = len(df)
churn_rate = (df["Churn"] == "Yes").mean() * 100

col1, col2 = st.columns(2)
col1.metric("Total Customers", f"{total_customers:,}")
col2.metric("Overall Churn Rate", f"{churn_rate:.2f}%")

# Step 5: Load saved model, scaler, and columns (used in the Predict tab)
model = joblib.load("churn_model.pkl")
scaler = joblib.load("scaler.pkl")
model_columns = joblib.load("model_columns.pkl")

load_dotenv()

# Step 6: ONE single row of tabs for the whole dashboard
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📈 Overview",
    "🔍 Churn Drivers",
    "🎯 Predict Churn Risk",
    "🧠 Model Explainability",
    "💬 Ask the AI Assistant"
])

with tab1:
    st.subheader("Churn by Key Segments")
    colA, colB = st.columns(2)

    with colA:
        contract_churn = df.groupby("Contract")["Churn"].apply(
            lambda x: (x == "Yes").mean() * 100
        ).sort_values(ascending=False)
        st.write("**Churn Rate by Contract Type**")
        st.bar_chart(contract_churn)

    with colB:
        payment_churn = df.groupby("PaymentMethod")["Churn"].apply(
            lambda x: (x == "Yes").mean() * 100
        ).sort_values(ascending=False)
        st.write("**Churn Rate by Payment Method**")
        st.bar_chart(payment_churn)

with tab2:
    st.subheader("Detailed Churn Driver Charts")
    st.image("charts/chart_churn_by_contract.png", caption="Churn Rate by Contract Type")
    st.image("charts/chart_churn_by_payment.png", caption="Churn Rate by Payment Method")
    st.image("charts/chart_tenure_distribution.png", caption="Tenure Distribution: Churned vs Stayed")
    st.image("charts/chart_monthlycharges_vs_churn.png", caption="Monthly Charges: Churned vs Stayed")

with tab3:
    st.subheader("Enter Customer Details")

    colA, colB, colC = st.columns(3)

    with colA:
        tenure = st.slider("Tenure (months)", 0, 72, 12)
        monthly_charges = st.slider("Monthly Charges ($)", 18.0, 120.0, 70.0)
        contract = st.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])

    with colB:
        internet_service = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
        payment_method = st.selectbox("Payment Method",
            ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"])
        senior_citizen = st.selectbox("Senior Citizen", ["No", "Yes"])

    with colC:
        streaming_tv = st.selectbox("Streaming TV", ["No", "Yes"])
        streaming_movies = st.selectbox("Streaming Movies", ["No", "Yes"])

    if st.button("Predict Churn Risk"):
        total_charges = tenure * monthly_charges

        input_data = pd.DataFrame([{
            "tenure": tenure,
            "MonthlyCharges": monthly_charges,
            "TotalCharges": total_charges,
            "SeniorCitizen": 1 if senior_citizen == "Yes" else 0,
            "Contract": contract,
            "InternetService": internet_service,
            "PaymentMethod": payment_method,
            "StreamingTV": streaming_tv,
            "StreamingMovies": streaming_movies,
        }])

        input_encoded = pd.get_dummies(input_data)

        for col in model_columns:
            if col not in input_encoded.columns:
                input_encoded[col] = 0

        input_encoded = input_encoded[model_columns]

        numeric_cols = ["tenure", "MonthlyCharges", "TotalCharges"]
        input_encoded[numeric_cols] = scaler.transform(input_encoded[numeric_cols])

        prediction = model.predict(input_encoded)[0]
        probability = model.predict_proba(input_encoded)[0][1] * 100

        st.markdown("---")
        if prediction == 1:
            st.error(f"⚠️ High Risk: {probability:.1f}% chance of churning")
        else:
            st.success(f"✅ Low Risk: {probability:.1f}% chance of churning")

with tab4:
    st.subheader("What Drives Churn Predictions?")
    st.markdown("""
    This chart shows which customer attributes have the biggest average impact 
    on the model's churn predictions, based on SHAP (SHapley Additive exPlanations) analysis.
    """)
    st.image("charts/shap_summary_plot.png", caption="Feature Importance (SHAP Values)")

    st.markdown("""
    **Key takeaways:**
    - **Tenure** is the single strongest predictor - newer customers are at highest risk
    - **Fiber optic internet** customers churn more, likely due to higher price sensitivity
    - **Contract type** matters significantly - long-term contracts reduce churn risk
    - **Monthly/Total charges** show that higher-paying customers are more likely to leave
    """)

with tab5:
    st.subheader("Ask Questions About Churn")

    data_summary = f"""
    You are a data analyst assistant for a telecom company's churn dataset.

    Dataset overview:
    - Total customers: {len(df)}
    - Overall churn rate: {(df['Churn'] == 'Yes').mean() * 100:.2f}%

    Key findings already discovered:
    - Month-to-month contracts churn at 42.71%, vs 2.83% for two-year contracts
    - Electronic check payment churns at 45.29%, vs ~15-17% for automatic payments
    - New customers (0-12 months tenure) churn at 47.44%, vs 9.51% for 49+ months
    - Fiber optic internet churns at 41.89%, vs 7.4% for no internet service
    - Senior citizens churn at 41.68%, nearly double non-seniors (23.61%)

    Answer questions about churn patterns using this context. Be concise and business-friendly.
    """

    llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0.3)

    user_question = st.text_input("Type your question here:")

    if user_question:
        response = llm.invoke([
            {"role": "system", "content": data_summary},
            {"role": "user", "content": user_question}
        ])
        st.markdown(f"**Assistant:** {response.content}")