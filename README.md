# 📈 Telecom Customer Churn Analytics Dashboard

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-336791?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/Predictive_Analytics-scikit--learn-F7931E?style=for-the-badge)

An analytics project that explores telecom customer churn patterns, identifies key factors contributing to customer loss, and builds an interactive dashboard to support customer retention decisions.

This project combines:

- SQL analysis
- Python data analytics
- Predictive analytics
- Explainable insights
- AI-assisted data exploration

to transform raw customer data into actionable business recommendations.

---

# 🎯 Business Problem

Customer churn is a major challenge for subscription-based businesses.

When customers leave, companies lose recurring revenue and valuable customer relationships.

This project aims to answer three key business questions:

### 1. Which customer segments have higher churn rates?

Using:

- SQL analysis
- Customer segmentation
- Exploratory data analysis

---

### 2. What factors contribute to customer churn?

Using:

- Customer behaviour analysis
- Data visualization
- Feature importance analysis

---

### 3. Which customers may require retention attention?

Using:

- Predictive analytics
- Customer risk identification

---

# 🚀 Live Demo

🌐 **Try the Interactive Dashboard**

👉 [Launch Live App](https://telecom-churn-analytics-jkqoc5w6txg7vcqfc36p5z.streamlit.app/)

> ⏳ The app may take 30–60 seconds to wake up on the first visit due to Streamlit Cloud free tier limitations.

---

# 📊 Dataset

**Source:** Kaggle — Telco Customer Churn Dataset

This project uses a telecom customer dataset containing customer demographic information, service details, account information, and churn status.

## Dataset Overview

- **Records:** 7,043 customers
- **Features:** 21 customer attributes
- **Target Variable:** Customer churn status (Yes / No)

## Key Data Fields

| Category | Examples |
|---|---|
| Customer Information | Gender, Senior Citizen, Partner, Dependents |
| Service Information | Internet Service, Phone Service, Streaming Services |
| Account Information | Contract Type, Payment Method, Paperless Billing |
| Customer Value | Monthly Charges, Total Charges, Tenure |
| Business Outcome | Customer Churn Status |

The dataset was analyzed to identify customer behaviour patterns, understand churn drivers, and develop a retention-focused analytics solution.

---

# 🛠 Tools & Skills Demonstrated

| Area | Tools |
|---|---|
| Data Analysis | SQL, Python (pandas) |
| Database | SQLite |
| Data Visualization | matplotlib, seaborn |
| Dashboard Development | Streamlit |
| Predictive Analytics | scikit-learn |
| AI Assistant | LangChain + Groq |

---
# 🔄 Project Workflow

## 1. Data Preparation

The raw telecom customer dataset was prepared for analysis by:

- Loading customer data into SQLite database
- Cleaning and transforming data
- Preparing structured data for SQL analysis and modelling

---

# 2. SQL Customer Analysis

SQL was used to explore customer churn patterns and identify business drivers.

Analysis performed:

- Overall churn rate
- Churn by contract type
- Churn by payment method
- Churn by customer tenure
- Churn by internet service type
- Churn by customer segments

Example business questions:

> Which customer groups have the highest churn rate?

> Are short-term customers more likely to leave?

> Which services are associated with higher churn?

---

# 3. Exploratory Data Analysis (EDA)

Python was used to visualize customer behaviour and identify patterns between churned and retained customers.

Analysis included:

- Customer demographics
- Service usage patterns
- Revenue-related indicators
- Customer tenure trends
- Churn distribution

---

# 4. Predictive Analytics

A predictive model was developed to identify customers who may have a higher likelihood of churn.

The model helps answer:

> "Which customers should the business prioritize for retention efforts?"

Model used:

- Logistic Regression

The model was evaluated based on its ability to identify customers who actually churned.

Result:

- Recall: **78%**

A higher recall was prioritized because identifying potential churn customers is more valuable for retention actions.

---

# 5. Understanding Churn Drivers

Model interpretation techniques were used to understand which factors contribute most to churn risk.

Key drivers identified:

- Contract type
- Customer tenure
- Payment method
- Internet service type
- Customer segment

These insights help translate analytical results into actionable business strategies.

---

# 6. AI Analytics Assistant

A lightweight AI assistant was built to allow users to explore customer insights using natural language questions.

Powered by:

- LangChain
- Groq LLM

Example questions:

> Which customer segment has the highest churn rate?

> Why are month-to-month customers more likely to leave?

> What are the main reasons customers churn?

The assistant helps non-technical users interact with data and discover insights more easily.

---

# 📊 Interactive Dashboard

The Streamlit dashboard combines analysis, prediction, and AI-assisted insights in one application.

## Dashboard Features

### 📈 Customer Churn Overview

Displays:

- Total customers
- Churned customers
- Overall churn rate
- Customer distribution

---

### 🔍 Churn Driver Analysis

Provides insights into:

- High-risk customer segments
- Behaviour patterns
- Main churn factors

---

### 🤖 Customer Risk Prediction

Allows users to:

- Input customer information
- Generate churn risk prediction
- Identify customers requiring attention

---

### 🧠 Explainable Insights

Shows:

- Important churn factors
- Reasons behind customer risk predictions

---

### 💬 AI Analytics Assistant

Allows users to ask questions about churn patterns through natural language.

---

# 🖼 Dashboard Screenshots

## 1. Executive Overview Dashboard

The overview page provides a high-level view of customer churn performance.

Includes:

- Total customers
- Churn rate
- Customer distribution
- Key KPIs

![Dashboard Overview](screenshots/overview.png)


---

## 2. Churn Driver Analysis

This page highlights the main factors contributing to customer churn.

Includes:

- Churn by contract type
- Churn by payment method
- Churn by customer segment
- Behaviour patterns

![Churn Drivers](screenshots/churn_drivers.png)


---

## 3. Customer Churn Prediction

Users can enter customer information and generate churn risk predictions.

Purpose:

- Identify potential high-risk customers
- Support proactive retention actions

![Churn Prediction](screenshots/prediction.png)


---

## 4. SHAP Explainability

Shows the factors influencing churn predictions.

Purpose:

- Improve transparency
- Explain why customers are classified as higher risk

![SHAP Explainability](screenshots/shap.png)


---

## 5. AI Analytics Assistant

Allows users to ask business questions and receive data-driven insights.

![AI Assistant](screenshots/ai_assistant.png)

---
# 📈 Key Business Insights

## Overall Churn Rate

**26.54%**

**1,869 out of 7,043 customers churned**

The analysis shows a significant customer retention opportunity, with more than one-quarter of customers leaving the service.

---

# Main Churn Drivers

The following factors were identified through SQL analysis, customer segmentation, and predictive model interpretation.

| Factor | Higher-Risk Segment | Churn Rate |
|---|---|---:|
| Contract Type | Month-to-month customers | 42.71% |
| Payment Method | Electronic check users | 45.29% |
| Customer Tenure | Customers within first 12 months | 47.44% |
| Internet Service | Fiber optic customers | 41.89% |
| Customer Segment | Senior citizens | 41.68% |

---

# 💡 Business Recommendations

Based on the analysis, the following retention opportunities were identified:

## 1. Encourage Long-Term Contracts

Month-to-month customers have a significantly higher churn rate.

Recommended actions:

- Introduce loyalty incentives
- Encourage annual or longer-term plans
- Improve contract value perception

---

## 2. Improve Early Customer Experience

Customers within their first 12 months show the highest churn risk.

Recommended actions:

- Strengthen onboarding journey
- Increase early engagement
- Provide proactive customer support

---

## 3. Review Payment Experience

Electronic check users show higher churn rates.

Recommended actions:

- Encourage automatic payment adoption
- Reduce payment friction
- Improve billing experience

---

## 4. Monitor High-Risk Customer Segments

Additional attention should be given to:

- Fiber optic customers
- Senior customer groups
- Customers with short tenure

---

# 📁 Repository Structure

```text
telecom-churn-analytics/

│
├── data/                    # Raw telecom churn dataset
├── charts/                  # Generated analysis charts
├── screenshots/             # Dashboard screenshots
│
├── churn_exploration.sql    # SQL analysis queries
├── load_data.py             # Load dataset into SQLite
├── eda_charts.py            # Generate EDA visualizations
├── train_model.py           # Train churn prediction model
├── shap_explain.py           # Generate model explanation charts
├── ai_agent.py              # AI analytics assistant
├── app.py                   # Streamlit dashboard application
│
├── telecom_churn.db         # SQLite database
├── churn_model.pkl          # Saved prediction model
├── scaler.pkl               # Feature scaler
├── model_columns.pkl        # Model feature reference
│
├── requirements.txt         # Python dependencies
└── README.md
```

---

# ⚙️ Run Locally

## Clone Repository

```bash
git clone https://github.com/joyceleehy/Telecom-Churn-Analytics.git
```

## Navigate to Project Folder

```bash
cd Telecom-Churn-Analytics
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Launch Dashboard

```bash
streamlit run app.py
```

---

# 📚 Skills Demonstrated

Through this project, I developed experience in:

- SQL business analysis
- Data cleaning and preparation
- Customer segmentation analysis
- Exploratory data analysis
- Dashboard development
- Predictive analytics
- Explainable insights
- AI-assisted analytics exploration

---

# 👤 Author

**Joyce Lee**

Data Analyst | Business Intelligence | Analytics

🔗 GitHub  
https://github.com/joyceleehy

🔗 Tableau Public  
https://public.tableau.com/app/profile/joyce.lee.how.yee

---

⭐ If you find this project useful, feel free to explore the repository.
