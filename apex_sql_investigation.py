import sqlite3
import pandas as pd
from colorama import init, Fore, Style

init(autoreset=True)

def investigate_apex():
    print("--- [3/6] RUNNING FORENSIC SQL INVESTIGATION ---")
    conn = sqlite3.connect("apex_investigation.db")

    print(Fore.RED + "\n🚨 RED FLAG 1: Potential Structuring (Smurfing) into Apex")
    query_smurfing = """
        SELECT DATE(Timestamp) as Date, 
               COUNT(*) as Number_of_Deposits,
               ROUND(SUM(Amount), 2) as Total_Deposited
        FROM Transactions
        WHERE Receiver = 'Apex Global Imports' 
          AND Amount BETWEEN 9000 AND 9999
        GROUP BY DATE(Timestamp)
        HAVING COUNT(*) >= 3
    """
    df_smurfing = pd.read_sql_query(query_smurfing, conn)
    print(Fore.RED + df_smurfing.to_string(index=False))

    print(Fore.RED + "\n🚨 RED FLAG 2: Rapid Movement (Pass-Through) from Apex to Dubai Shell Co.")
    query_mule = """
        SELECT T1.Timestamp as In_Time,
               T1.Sender as Source,
               T1.Amount as Money_In,
               T2.Timestamp as Out_Time,
               T2.Receiver as Destination,
               T2.Amount as Money_Out
        FROM Transactions T1
        JOIN Transactions T2 
          ON DATE(T1.Timestamp) = DATE(T2.Timestamp)
        WHERE T1.Receiver = 'Apex Global Imports'
          AND T2.Sender = 'Apex Global Imports'
          AND T1.Amount > 50000 
          AND T2.Amount > 50000
        LIMIT 10
    """
    df_mule = pd.read_sql_query(query_mule, conn)
    print(Fore.RED + df_mule.to_string(index=False))

    conn.close()
    print(Style.RESET_ALL + "\nInvestigation Queries Complete.\n")

if __name__ == "__main__":
    investigate_apex()