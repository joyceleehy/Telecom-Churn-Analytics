# AI-Powered Telecom Churn Analytics Platform

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-336791?style=for-the-badge)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![SHAP](https://img.shields.io/badge/SHAP-FF6F00?style=for-the-badge)
![LangChain](https://img.shields.io/badge/LangChain-000000?style=for-the-badge)
![Groq](https://img.shields.io/badge/Groq-000000?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

An end-to-end customer analytics platform that helps telecom businesses understand **why customers churn, predict future churn risks, and identify actionable retention opportunities** using SQL, Python, Machine Learning, Explainable AI, and Generative AI.

---

# 🎯 Business Problem

Customer churn directly impacts recurring revenue for subscription-based businesses.

Instead of reacting after customers leave, businesses need to identify high-risk customers early and understand the factors influencing churn.

This project builds an AI-powered analytics platform to answer three key business questions:

## 1️⃣ What customer segments have the highest churn risk?

Using:

- SQL business analysis
- Exploratory Data Analysis (EDA)

---

## 2️⃣ Which customers are most likely to churn?

Using:

- Machine Learning prediction models
- Customer risk scoring

---

## 3️⃣ Why are customers likely to churn?

Using:

- SHAP Explainable AI
- Generative AI analytics assistant

---

# 🚀 Live Demo

🌐 **Try the Interactive Telecom Churn Analytics Platform**

👉 [Launch Live App](https://telecom-churn-analytics-jkqoc5w6txg7vcqfc36p5z.streamlit.app/)

Explore:
- 📊 Customer churn insights
- 🤖 Churn prediction
- 🧠 SHAP explainability
- 💬 AI analytics assistant

> ⏳ Note: The application may take 30–60 seconds to load on the first visit because it is hosted on Streamlit Cloud's free tier.
---

# 📊 Dataset

**Source:** Kaggle — Telco Customer Churn Dataset

Dataset contains approximately:

- 7,000 customer records
- 21 customer attributes

Features include:

- Contract type
- Payment method
- Internet service
- Customer tenure
- Monthly charges
- Total charges
- Churn status (Yes / No)

---

# 🛠 Technology Stack

| Area | Tools |
|------|------|
| Data Storage | SQLite |
| Data Analysis | SQL, Python (pandas) |
| Data Visualization | matplotlib, seaborn, Streamlit |
| Machine Learning | scikit-learn |
| Model Explainability | SHAP |
| Generative AI | LangChain + Groq (Llama 3.1 8B Instant) |
| Application | Streamlit |

---

# 🏗 Solution Architecture

```text
                    CSV Dataset
                         │
                         ▼
                 SQLite Database
                         │
        ┌────────────────┼────────────────┐
        │                │                │
        ▼                ▼                ▼
 SQL Business      Python EDA       Machine Learning
 Analysis          Analysis          Prediction
        │                │                │
        └────────────────┼────────────────┘
                         │
                         ▼
              SHAP Explainability
                         │
                         ▼
             LangChain + Groq AI Agent
                         │
                         ▼
              Streamlit Analytics App
```

---

# 🔄 End-to-End Analytics Workflow

## 1. Data Engineering & Preparation

The raw telecom customer dataset was transformed into an analytics-ready format.

Activities:

- Loaded CSV data into SQLite database
- Structured data for analytical querying
- Cleaned missing values
- Prepared features for machine learning

---

## 2. SQL Business Analysis

SQL was used to explore customer churn patterns and identify business drivers.

Analysis included:

- Overall churn rate
- Churn by contract type
- Churn by payment method
- Churn by tenure cohort
- Churn by internet service type
- Churn by senior citizen status
- High-risk customer segmentation

---

## 3. Exploratory Data Analysis (EDA)

Python visualizations were created to identify:

- Customer behaviour patterns
- Revenue-related churn indicators
- Relationships between customer characteristics and churn
- Potential retention opportunities

---
# 4. Churn Prediction Model

Machine learning models were developed to predict customers with a higher probability of churn.

## Models Evaluated

- Logistic Regression
- Random Forest

## Model Development Process

The workflow included:

- Feature preparation
- Train-test split
- Feature scaling
- Model training
- Model comparison
- Handling class imbalance using class weighting

## Model Selection

The final model selected was:

**Logistic Regression with class balancing**

The model prioritizes identifying customers who are likely to churn, making it more suitable for a customer retention use case where missing high-risk customers has a higher business impact.

---

# 5. Explainable AI (SHAP)

Machine learning predictions alone are not enough for business decision-making.

SHAP (SHapley Additive exPlanations) was used to explain:

- Which factors influence churn predictions
- Why specific customers are classified as high-risk
- Which customer characteristics contribute most to churn risk

This improves transparency and allows business teams to understand the reasoning behind model predictions.

---

# 6. AI Analytics Assistant

A Generative AI-powered analytics assistant was developed using:

- LangChain
- Groq LLM (Llama 3.1 8B Instant)

The assistant allows non-technical users to explore customer churn insights using natural language questions.

Example questions:

> Which customer segment has the highest churn rate?

> Why are month-to-month customers more likely to leave?

> Which payment method has the highest churn?

The AI agent converts business questions into data-driven responses and helps make analytics more accessible.

AI-generated responses were validated against SQL analysis results before being used for business interpretation.

---

# 7. Interactive Dashboard

A Streamlit application was developed to combine analytics, machine learning, and AI capabilities into one interactive platform.

## Dashboard Components

### 📊 Customer Churn Overview

Provides:

- Total customers
- Churn customers
- Overall churn rate
- Customer distribution

---

### 🔍 Churn Driver Analysis

Shows:

- Key churn patterns
- High-risk customer segments
- Behavioural trends

---

### 🤖 Churn Prediction Tool

Allows users to:

- Enter customer information
- Generate churn probability
- Identify customers requiring retention attention

---

### 🧠 SHAP Explainability

Provides:

- Feature importance
- Prediction explanations
- Understanding of churn drivers

---

### 💬 AI Analytics Assistant

Enables users to:

- Ask questions naturally
- Explore customer insights
- Receive AI-generated explanations

---

# ✨ Dashboard Features

- Executive KPI dashboard
- Customer churn analysis
- SQL-driven business insights
- Customer risk prediction
- SHAP model explanations
- AI-powered analytics assistant

---

# 📈 Key Business Insights

## Overall Churn Rate

**26.54%**

**1,869 out of 7,043 customers churned**

The high churn rate highlights a significant customer retention challenge and demonstrates the importance of proactive churn prediction.

---

# Top Churn Drivers Identified

The following churn drivers were consistently identified through:

- SQL analysis
- Exploratory data analysis
- Machine learning interpretation using SHAP

| Driver | Highest-Risk Segment | Churn Rate | Lowest-Risk Segment | Churn Rate |
|---|---|---:|---|---:|
| Contract Type | Month-to-month | 42.71% | Two-year Contract | 2.83% |
| Internet Service | Fiber Optic | 41.89% | No Internet Service | 7.40% |
| Payment Method | Electronic Check | 45.29% | Credit Card (Automatic) | 15.24% |
| Customer Tenure | 0–12 Months | 47.44% | 49+ Months | 9.51% |
| Senior Citizen Status | Senior Citizens | 41.68% | Non-Seniors | 23.61% |

---

# 🤖 Machine Learning Performance

The final production model:

**Logistic Regression with class balancing**

| Metric | Result |
|---|---:|
| Recall | 78% |
| Objective | Identify customers likely to churn |

Recall was prioritized because the business objective is to identify as many potential churn customers as possible before they leave.

---

# 💡 Business Recommendations

Based on the analysis:

## 1. Contract Retention Strategy

Encourage month-to-month customers to upgrade to longer-term contracts through:

- Loyalty benefits
- Contract incentives
- Retention campaigns

---

## 2. Payment Method Optimization

Encourage customers using electronic checks to adopt automatic payment methods to reduce friction and improve retention.

---

## 3. Early Customer Engagement

Customers within their first 12 months show the highest churn risk.

Recommended actions:

- Improve onboarding experience
- Increase early engagement
- Provide proactive customer support

---

## 4. Premium Segment Retention

Fiber optic customers show higher churn despite being a premium service segment.

Recommended actions:

- Review service satisfaction
- Monitor pricing concerns
- Improve customer experience

---

## 5. Targeted Customer Retention

Senior citizens represent a higher-risk segment.

Recommended actions:

- Provide personalized support
- Develop targeted communication strategies

---
# 🖼 Screenshots

## Executive Dashboard

![Dashboard Overview](screenshots/overview.png)

---

## Churn Driver Analysis

![Churn Drivers](screenshots/churn_drivers.png)

---

## Customer Churn Prediction

![Churn Prediction](screenshots/prediction.png)

---

## SHAP Explainability

![SHAP Explainability](screenshots/shap.png)

---

## AI Analytics Assistant

![AI Assistant](screenshots/ai_assistant.png)

---

# 📁 Repository Structure

```text
telecom-churn-analytics/
│
├── data/                         # Raw telecom churn dataset
├── charts/                       # Generated EDA and SHAP charts
├── screenshots/                  # Dashboard screenshots
│
├── churn_exploration.sql         # SQL analysis and business findings
├── load_data.py                  # Load CSV data into SQLite database
├── eda_charts.py                 # Generate exploratory analysis charts
├── train_model.py                # Train and save churn prediction model
├── shap_explain.py               # Generate SHAP explainability charts
├── ai_agent.py                   # AI-powered analytics assistant
├── app.py                        # Streamlit dashboard application
│
├── telecom_churn.db              # SQLite database
├── churn_model.pkl               # Saved trained ML model
├── scaler.pkl                    # Saved feature scaler
├── model_columns.pkl             # Saved model feature columns
│
├── requirements.txt              # Python dependencies
└── README.md
```

---

# ⚙️ Run Locally

## 1. Clone Repository

```bash
git clone https://github.com/joyceleehy/Telecom-Churn-Analytics.git
```

## 2. Navigate to Project Folder

```bash
cd Telecom-Churn-Analytics
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## 4. Launch Streamlit Dashboard

```bash
streamlit run app.py
```

---

# 📌 Future Improvements

Potential enhancements:

- Add real-time customer churn monitoring
- Connect dashboard with cloud databases
- Automate retention alerts using workflow automation tools
- Improve prediction accuracy with additional algorithms
- Add customer lifetime value (CLV) analysis
- Integrate real-time CRM data sources

---

# 📚 Key Learning Outcomes

Through this project, I developed experience in:

- SQL-based business analysis
- Data cleaning and preparation
- Exploratory data analysis
- Machine learning classification
- Model evaluation and class imbalance handling
- Explainable AI using SHAP
- Generative AI integration
- Building interactive analytics applications with Streamlit

---

# 👤 Author

## Joyce Lee

Data Analyst | Business Intelligence | AI-Powered Analytics

🔗 GitHub  
https://github.com/joyceleehy

🔗 Tableau Public  
https://public.tableau.com/app/profile/joyce.lee.how.yee

---

⭐ If you find this project useful, feel free to explore the repository or connect with me.
