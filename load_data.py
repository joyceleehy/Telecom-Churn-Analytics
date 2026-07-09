import pandas as pd
import sqlite3

# Step 1: Read the CSV file into a pandas DataFrame (like loading a sheet into Excel)
df = pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Step 2: Connect to (or create) a SQLite database file
conn = sqlite3.connect("telecom_churn.db")

# Step 3: Write the DataFrame into a table called 'customers'
df.to_sql("customers", conn, if_exists="replace", index=False)

# Step 4: Close the connection
conn.close()

print("Data successfully loaded into telecom_churn.db")
print(f"Total rows loaded: {len(df)}")