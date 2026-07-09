import pandas as pd
import sqlite3
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, classification_report

# Step 1: Load data from SQLite
conn = sqlite3.connect("telecom_churn.db")
df = pd.read_sql("SELECT * FROM customers", conn)
conn.close()

# Step 2: Drop columns that aren't useful for prediction
df = df.drop(columns=["customerID"])

# Step 3: Some 'TotalCharges' values are blank spaces instead of numbers - fix that
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df["TotalCharges"] = df["TotalCharges"].fillna(df["TotalCharges"].median())

# Step 4: Convert the target column (Churn) into 1/0
df["Churn"] = df["Churn"].map({"Yes": 1, "No": 0})

# Step 5: One-hot encode all remaining text (categorical) columns
df_encoded = pd.get_dummies(df, drop_first=True)

# Step 6: Scale numeric columns so they're on a comparable range
numeric_cols = ["tenure", "MonthlyCharges", "TotalCharges"]
scaler = StandardScaler()
df_encoded[numeric_cols] = scaler.fit_transform(df_encoded[numeric_cols])

print("Data prepared successfully!")
print(f"Shape before encoding: {df.shape}")
print(f"Shape after encoding: {df_encoded.shape}")

# Step 7: Separate features (X) from target (y)
X = df_encoded.drop(columns=["Churn"])
y = df_encoded["Churn"]

# Step 8: Split into training (80%) and testing (20%) sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print(f"\nTraining set size: {X_train.shape[0]} customers")
print(f"Test set size: {X_test.shape[0]} customers")

# Step 9: Train Logistic Regression (with class balancing)
log_model = LogisticRegression(max_iter=1000, class_weight="balanced")
log_model.fit(X_train, y_train)
log_preds = log_model.predict(X_test)

print("\n=== Logistic Regression Results (Balanced) ===")
print(f"Accuracy: {accuracy_score(y_test, log_preds):.4f}")
print(f"Precision: {precision_score(y_test, log_preds):.4f}")
print(f"Recall: {recall_score(y_test, log_preds):.4f}")

# Step 10: Train Random Forest (with class balancing)
rf_model = RandomForestClassifier(n_estimators=100, random_state=42, class_weight="balanced")
rf_model.fit(X_train, y_train)
rf_preds = rf_model.predict(X_test)

print("\n=== Random Forest Results (Balanced) ===")
print(f"Accuracy: {accuracy_score(y_test, rf_preds):.4f}")
print(f"Precision: {precision_score(y_test, rf_preds):.4f}")
print(f"Recall: {recall_score(y_test, rf_preds):.4f}")

import joblib

# Step 11: Save the final model (Balanced Logistic Regression) for later use
joblib.dump(log_model, "churn_model.pkl")
joblib.dump(scaler, "scaler.pkl")
joblib.dump(list(X.columns), "model_columns.pkl")

print("\nModel saved as churn_model.pkl")
print("Scaler saved as scaler.pkl")
print("Model columns saved as model_columns.pkl")