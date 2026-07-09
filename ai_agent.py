import pandas as pd
import sqlite3
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Step 1: Load the Groq API key from .env
load_dotenv()

# Step 2: Load our data from SQLite
conn = sqlite3.connect("telecom_churn.db")
df = pd.read_sql("SELECT * FROM customers", conn)
conn.close()

# Step 3: Prepare a data summary to give the AI context about our dataset
data_summary = f"""
You are a data analyst assistant for a telecom company's churn dataset.

Dataset overview:
- Total customers: {len(df)}
- Overall churn rate: {(df['Churn'] == 'Yes').mean() * 100:.2f}%
- Columns available: {', '.join(df.columns)}

Key findings already discovered:
- Month-to-month contracts churn at 42.71%, vs 2.83% for two-year contracts
- Electronic check payment churns at 45.29%, vs ~15-17% for automatic payments
- New customers (0-12 months tenure) churn at 47.44%, vs 9.51% for 49+ months
- Fiber optic internet churns at 41.89%, vs 7.4% for no internet service

Answer questions about churn patterns using this context. Be concise and business-friendly.
"""

# Step 4: Connect to Groq's AI model
llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0.3)

# Step 5: Simple chat loop - ask questions, get answers
print("=== Telecom Churn AI Assistant ===")
print("Ask a question about churn (or type 'exit' to quit)\n")

while True:
    question = input("You: ")
    if question.lower() == "exit":
        break

    response = llm.invoke([
        {"role": "system", "content": data_summary},
        {"role": "user", "content": question}
    ])

    print(f"\nAssistant: {response.content}\n")
    