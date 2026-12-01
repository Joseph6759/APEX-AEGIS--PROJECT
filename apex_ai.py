import pandas as pd
import numpy as np
import sqlite3
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

def run_apex_ai():
    print("--- [4/6] RUNNING AI ANOMALY DETECTION ---")
    
    conn = sqlite3.connect("apex_investigation.db")
    df = pd.read_sql_query("SELECT * FROM Transactions", conn)
    conn.close()

    df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')
    df = df.dropna(subset=['Amount'])

    df["Timestamp"] = pd.to_datetime(df["Timestamp"])
    df["Hour"] = df["Timestamp"].dt.hour

    X = df[["Amount", "Hour"]].copy()

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = IsolationForest(contamination=0.01, random_state=42)
    df["Anomaly"] = model.fit_predict(X_scaled)

    anomalies = df[df["Anomaly"] == -1]
    print(f"\nAI flagged {len(anomalies)} suspicious transactions.")

    plt.figure(figsize=(12, 6))
    sns.scatterplot(data=df[df["Anomaly"] == 1], x="Hour", y="Amount", color="blue", alpha=0.3, label="Normal Business")
    sns.scatterplot(data=anomalies, x="Hour", y="Amount", color="red", s=100, label="AI Flagged Anomaly")
    
    plt.title("AI Anomaly Detection by PYTHON: Apex Global Imports", fontsize=16, fontweight="bold")
    plt.xlabel("Hour of Day")
    plt.ylabel("Transaction Amount ($)")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    
    plt.savefig("apex_ai_anomalies.png", dpi=300)
    print("Success! Chart saved as 'apex_ai_anomalies.png'")
    plt.show()

if __name__ == "__main__":
    run_apex_ai()