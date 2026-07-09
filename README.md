# AI-Powered Telecom Churn Analytics Platform

An end-to-end customer analytics solution that helps a telecom business understand **why customers leave, predict future churn risks, and identify actionable retention opportunities** using SQL, Python, Machine Learning, and Generative AI.

## 🎯 Business Problem

Customer churn directly impacts recurring revenue for subscription-based businesses. This project builds an analytics platform to answer three key business questions:

1. **What customer segments have the highest churn risk?**
   → SQL analysis + exploratory analytics

2. **Which customers are most likely to churn?**
   → Machine learning prediction model

3. **Why are customers likely to churn, and what actions can businesses take?**
   → Explainable AI + GenAI-powered analytics assistant

---

## 🚀 Live Demo

**[View Live Demo](https://telecom-churn-analytics-jkqoc5w6txg7vcqfc36p5z.streamlit.app/)**

---

## 📊 Dataset

**Source:** Kaggle — Telco Customer Churn Dataset

* ~7,000 customer records
* 21 customer attributes
* Includes:

  * Contract type
  * Payment method
  * Internet service
  * Customer tenure
  * Monthly charges
  * Total charges
  * Churn status

---

## 🛠️ Technology Stack

| Area                 | Tools                          |
| -------------------- | ------------------------------ |
| Data Storage         | SQLite                         |
| Data Analysis        | SQL, Python (pandas)           |
| Data Visualization   | matplotlib, seaborn, Streamlit |
| Machine Learning     | scikit-learn                   |
| Model Explainability | SHAP                           |
| Generative AI        | LangChain + Groq LLM           |
| Application          | Streamlit                      |

---

## 🔄 End-to-End Analytics Workflow

### 1. Data Engineering & Preparation

* Loaded raw telecom customer data into SQLite
* Created structured tables for analytical querying
* Cleaned missing values and prepared features for modeling

### 2. SQL Business Analysis

Performed customer churn analysis including:

* Churn rate by contract type
* Churn patterns by payment method
* Customer lifetime/tenure analysis (cohort analysis)
* Churn rate by internet service type
* Churn rate by senior citizen status
* High-risk customer segmentation

### 3. Exploratory Data Analysis

Used Python visualization to identify:

* Customer behaviour patterns
* Revenue-related churn indicators
* Key segments contributing to customer loss

### 4. Churn Prediction Model

Built machine learning models to predict customers with higher churn probability:

Models tested:

* Logistic Regression (final model, with class balancing)
* Random Forest

Evaluation included:

* Accuracy
* Precision
* Recall
* Model comparison, including the trade-off between recall and precision when handling class imbalance

### 5. Explainable AI (SHAP)

Applied SHAP analysis to understand:

* Which factors influence churn predictions
* Why specific customers are classified as high-risk
* Key churn drivers for business decision-making

### 6. AI Analytics Assistant

Built a GenAI-powered chat assistant (LangChain + Groq, llama-3.1-8b-instant) allowing users to ask business questions in natural language.

Examples:

> "Which customer segment has the highest churn rate?"

> "Why are month-to-month customers more likely to leave?"

The AI agent converts questions into data-driven insights, making analytics accessible to non-technical stakeholders. AI-generated claims were spot-checked against the underlying SQL data to confirm accuracy before being trusted in analysis.

### 7. Interactive Dashboard

Developed a Streamlit application combining:

* Customer churn overview (KPIs + charts)
* Detailed churn driver visualizations
* Live churn risk prediction tool
* SHAP-based explainability
* AI-powered chat exploration

---

## 📈 Key Business Insights

**Overall churn rate: 26.54%** (1,869 of 7,043 customers) — a high churn rate for a subscription business, confirming this is a real, worth-solving problem.

Five consistent churn drivers were identified through SQL analysis and confirmed by the machine learning model's SHAP explainability results:

| Driver | Highest-Risk Segment | Churn Rate | Lowest-Risk Segment | Churn Rate |
|---|---|---|---|---|
| **Contract type** | Month-to-month | 42.71% | Two year | 2.83% |
| **Internet service** | Fiber optic | 41.89% | No internet | 7.4% |
| **Payment method** | Electronic check | 45.29% | Credit card (automatic) | 15.24% |
| **Tenure** | 0-12 months | 47.44% | 49+ months | 9.51% |
| **Senior citizen status** | Senior citizens | 41.68% | Non-seniors | 23.61% |

**Machine learning model:** A Logistic Regression model (with class balancing to address the imbalanced churn/non-churn split) achieved 78% recall — successfully identifying roughly 4 out of 5 customers who actually churned, prioritizing catching at-risk customers over minimizing false alarms, which is the more business-relevant trade-off for a retention use case.

**Business implications:**
* Incentivize month-to-month customers to upgrade to annual/two-year contracts
* Encourage electronic check users to switch to automatic payment methods
* Focus retention efforts most heavily on customers in their first 12 months (the highest-risk "onboarding cliff")
* Give proactive retention attention to fiber optic customers despite being the "premium" segment
* Consider senior citizens as a distinct, higher-risk segment for tailored retention outreach

---

## 🖼️ Screenshots

**Overview**
![Dashboard Overview](screenshots/overview.png)

**Churn Drivers**
![Churn Drivers](screenshots/churn_drivers.png)

**Predict Churn Risk**
![Churn Prediction Tool](screenshots/prediction.png)

**Model Explainability (SHAP)**
![SHAP Explainability](screenshots/shap.png)

**Ask the AI Assistant**
![AI Assistant](screenshots/ai_assistant.png)

---

## 📁 Repository Structure
telecom-churn-analytics/
│
├── data/                              # Raw dataset
├── charts/                            # Generated EDA & SHAP chart images
├── screenshots/                       # Dashboard screenshots for README
├── churn_exploration.sql              # SQL queries with findings & business reasoning
├── load_data.py                       # Loads CSV into SQLite
├── eda_charts.py                      # Generates EDA visualizations
├── train_model.py                     # Trains and saves the churn prediction model
├── shap_explain.py                    # Generates SHAP explainability chart
├── ai_agent.py                        # Standalone AI chat agent (terminal version)
├── app.py                             # Streamlit dashboard (main application)
├── telecom_churn.db                   # SQLite database
├── churn_model.pkl                    # Saved trained model
├── scaler.pkl                         # Saved feature scaler
├── model_columns.pkl                  # Saved model column reference
├── requirements.txt                   # Python dependencies
└── README.md

---

## ⚙️ Run Locally

```bash
git clone https://github.com/joyceleehy/Telecom-Churn-Analytics.git

cd Telecom-Churn-Analytics

pip install -r requirements.txt

python -m streamlit run app.py
```

---

## 👤 Author

**Joyce Lee**

GitHub: github.com/joyceleehy

Tableau Public: public.tableau.com/app/profile/joyce.lee.how.yee