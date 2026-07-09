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
i want screenshot and live demo link in readmeCharted pathway for integrating screenshots and deployment linkCharted pathway for integrating screenshots and deployment linkGot it — let's get both sorted, starting with deployment since that's what unlocks the Live Demo link.
Step 1: Deploy to Streamlit Cloud
What this does and why: Streamlit Cloud is a free hosting service that takes your GitHub repo and runs it live on the internet — so anyone (recruiters, interviewers) can open a link and interact with your dashboard directly, without installing anything.
How to deploy:

Go to https://share.streamlit.io
Sign in with your GitHub account (same one your repo is on)
Click "New app" (or "Create app")
Fill in:

Repository: joyceleehy/Telecom-Churn-Analytics
Branch: main
Main file path: app.py


Click "Advanced settings" (important step) — we need to add your Groq API key here, since your .env file was intentionally excluded from GitHub for security. Add:

Key: GROQ_API_KEY
Value: your actual Groq API key


Click Deploy

It'll take a minute or two to build. Once done, you'll get a URL like:
https://telecom-churn-analytics-xxxxx.streamlit.app
Try this now and share the URL you get once it's deployed — then I'll update your README with both the live link and confirm the screenshots are showing correctly.https://telecom-churn-analytics-jkqoc5w6txg7vcqfc36p5z.streamlit.app/That's a great, working live link! Let's add it to the README now, along with confirming the screenshots section is properly set up.Edited 2 filesEdited 2 filesLive demo link added. Now let's update this in your actual VS Code file.
In your README.md in VS Code, find this line:
*(Link to deployed Streamlit app - to be added)*
Replace it with:
**[View Live Demo](https://telecom-churn-analytics-jkqoc5w6txg7vcqfc36p5z.streamlit.app/)**
Save the file (Ctrl + S).
Now, about the screenshots — since your live app is working, that confirms app.py and all your model/data files pushed correctly. Let's just double check the screenshots specifically:
Can you go to your GitHub repo page (https://github.com/joyceleehy/Telecom-Churn-Analytics) and tell me — do you see a screenshots folder listed among your files there? This will confirm whether those 5 images actually got pushed, or if we need to add them.i want screenshot in the READMEAssessed screenshot integration requirements and folder verificationAssessed screenshot integration requirements and folder verificationGood news — the screenshots section is already written into your README (referencing screenshots/overview.png, screenshots/churn_drivers.png, etc.). We just need to make sure that screenshots folder actually gets pushed to GitHub, since GitHub reads those images directly from your repo's files — no separate upload needed once it's there.
Let's verify and push it now:
Step 1: Check if the folder is already in your project
In VS Code, look at your file explorer — do you see a screenshots folder with 5 PNG files inside it (overview.png, churn_drivers.png, prediction.png, shap.png, ai_assistant.png)?
Step 2: Push it (and the updated README) to GitHub
Run these commands in your terminal:
powershellgit add .
git commit -m "Add screenshots and live demo link to README"
git push
This will push both the screenshots folder (if it wasn't already pushed) and your updated README.md with the new live demo link.
Step 3: Verify on GitHub
Go to https://github.com/joyceleehy/Telecom-Churn-Analytics and scroll down — your README should now render at the bottom of the page, showing the 5 screenshots inline and a clickable "View Live Demo" link.
Try this and let me know what you see!give me full update readmeAssembled comprehensive README with live demo integrationAssembled comprehensive README with live demo integrationHere's the full, updated README — copy this into your README.md in VS Code (select all, delete, paste this):
markdown# AI-Powered Telecom Churn Analytics Platform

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