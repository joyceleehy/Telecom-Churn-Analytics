import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Connect to our SQLite database and load the customers table
conn = sqlite3.connect("telecom_churn.db")
df = pd.read_sql("SELECT * FROM customers", conn)
conn.close()

# Step 2: Set a nice visual style for our charts
sns.set_style("whitegrid")

# Chart 1: Churn rate by contract type
plt.figure(figsize=(8, 5))
churn_by_contract = df.groupby("Contract")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
).sort_values(ascending=False)

sns.barplot(x=churn_by_contract.index, y=churn_by_contract.values,
            hue=churn_by_contract.index, palette="Reds_r", legend=False)
plt.title("Churn Rate by Contract Type", fontsize=14, fontweight="bold")
plt.xlabel("Contract Type")
plt.ylabel("Churn Rate (%)")
plt.tight_layout()

plt.savefig("charts/chart_churn_by_contract.png")
print("Chart saved as charts/chart_churn_by_contract.png")
plt.show()

# Chart 2: Churn rate by payment method
plt.figure(figsize=(9, 5))
churn_by_payment = df.groupby("PaymentMethod")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
).sort_values(ascending=False)

sns.barplot(x=churn_by_payment.index, y=churn_by_payment.values,
            hue=churn_by_payment.index, palette="Reds_r", legend=False)
plt.title("Churn Rate by Payment Method", fontsize=14, fontweight="bold")
plt.xlabel("Payment Method")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig("charts/chart_churn_by_payment.png")
print("Chart saved as charts/chart_churn_by_payment.png")
plt.show()

# Chart 3: Tenure distribution - churned vs stayed
plt.figure(figsize=(9, 5))
sns.histplot(data=df, x="tenure", hue="Churn", bins=30, kde=True, palette=["#2ecc71", "#e74c3c"])
plt.title("Customer Tenure Distribution: Churned vs Stayed", fontsize=14, fontweight="bold")
plt.xlabel("Tenure (Months)")
plt.ylabel("Number of Customers")
plt.tight_layout()

plt.savefig("charts/chart_tenure_distribution.png")
print("Chart saved as charts/chart_tenure_distribution.png")
plt.show()

# Chart 4: Monthly charges vs churn
plt.figure(figsize=(7, 5))
sns.boxplot(data=df, x="Churn", y="MonthlyCharges", hue="Churn",
            palette={"No": "#2ecc71", "Yes": "#e74c3c"}, legend=False)
plt.title("Monthly Charges: Churned vs Stayed Customers", fontsize=14, fontweight="bold")
plt.xlabel("Churn")
plt.ylabel("Monthly Charges ($)")
plt.tight_layout()

plt.savefig("charts/chart_monthlycharges_vs_churn.png")
print("Chart saved as charts/chart_monthlycharges_vs_churn.png")
plt.show()