import os
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def run_analytics():
    print("--- [6/6] RUNNING GRAPHIC ANALYTICS ---")
    os.makedirs("apex_charts", exist_ok=True)
    conn = sqlite3.connect("apex_investigation.db")
    df = pd.read_sql_query("SELECT * FROM Transactions", conn)
    conn.close()

    df["Timestamp"] = pd.to_datetime(df["Timestamp"])
    df["Hour"] = df["Timestamp"].dt.hour
    sns.set_theme(style="whitegrid")

    plt.figure(figsize=(10, 5))
    sns.countplot(data=df, x="Hour", color="steelblue")
    plt.title("Transaction Volume by Hour of Day", fontsize=14, fontweight="bold")
    plt.savefig("apex_charts/hourly_volume.png", dpi=300)
    plt.close()

    plt.figure(figsize=(10, 5))
    top_rec = df.groupby("Receiver")["Amount"].sum().sort_values(ascending=False).head(10)
    sns.barplot(x=top_rec.values, y=top_rec.index, hue=top_rec.index, palette="flare", legend=False)
    plt.title("Top 10 Receivers by Total Amount", fontsize=14, fontweight="bold")
    plt.savefig("apex_charts/top_receivers.png", dpi=300)
    plt.close()
    print("Charts saved in 'apex_charts' folder.")

if __name__ == "__main__":
    run_analytics()