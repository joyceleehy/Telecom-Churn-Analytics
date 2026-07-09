import pandas as pd
import sqlite3
import joblib
import shap
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split

# Step 1: Load the saved model, scaler, and column list
model = joblib.load("churn_model.pkl")
scaler = joblib.load("scaler.pkl")
model_columns = joblib.load("model_columns.pkl")

# Step 2: Reload and prepare the data exactly like we did in train_model.py
conn = sqlite3.connect("telecom_churn.db")
df = pd.read_sql("SELECT * FROM customers", conn)
conn.close()

df = df.drop(columns=["customerID"])
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df["TotalCharges"] = df["TotalCharges"].fillna(df["TotalCharges"].median())
df["Churn"] = df["Churn"].map({"Yes": 1, "No": 0})
df_encoded = pd.get_dummies(df, drop_first=True)

numeric_cols = ["tenure", "MonthlyCharges", "TotalCharges"]
df_encoded[numeric_cols] = scaler.transform(df_encoded[numeric_cols])

X = df_encoded[model_columns]
y = df_encoded["Churn"]

# Step 3: Recreate the same train/test split (same random_state so it matches)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Step 4: Create a SHAP explainer for our Logistic Regression model
explainer = shap.LinearExplainer(model, X_train)
shap_values = explainer(X_test)

# Step 5: Create a bar plot - shows which features matter most overall (average impact)
plt.figure()
shap.plots.bar(shap_values, show=False)
plt.tight_layout()
plt.savefig("charts/shap_summary_plot.png")
print("SHAP summary plot saved as charts/shap_summary_plot.png")
plt.show()
