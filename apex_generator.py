import pandas as pd
import numpy as np
import random
from datetime import datetime,timedelta

def generate_apex_data():
    print("---[1/6 ] GENERATING APEX GLOBAL IMPORTS DATA---")
    np.random.seed(42)
    random.seed(42)

    data=[]
    start_date=datetime(2025, 1,1)

    for _ in range(5000):
        sender=f"Vendor -{random.randint(1, 50)}"
        amount=round(np.random.uniform(100, 10000), 2)
        timestamp=start_date+timedelta(days=random.randint(0, 180),hours=random.randint(8,17))
        data.append([timestamp, sender, "Apex Global Imports","Normal Business"])


    print("InjectingSmurfing Patters...")
    for day in [15,45,75,105,135]:
     base_time = start_date + timedelta(days=day, hours=10)
    for i in range(8):
        sender=f"Fake-Customer-{random.randint(1,100)}"
        amount=round(np.random.uniform(9000, 9999), 2)
        timestamp = base_time +timedelta(minutes=i*5)
        data.append([timestamp, sender, "Apex Global Imports",amount, "Smurfing(In)"])


    print("Injecting Rapid Movement Patterns...")
    for day in [16,46,76,106,136]:
     timestamp_in= start_date + timedelta(days=day, hours=9)
    timestamp_out = timestamp_in +timedelta(minutes=14)

    data.append([timestamp_in,"Smurf Consolidation", "Apex Global Import", 76000.00, "Rapid Movement(In)"])

    data.append([timestamp_out, "Apex Global Imports", "Dubai Shell Co.", 75500.00,"Rapid Movement(Out)"])

    df=pd.DataFrame(data, columns=["Timestamp", "Sender", "Receiver","Amount", "Label"])
    df=df.sort_values(by="Timestamp").reset_index(drop=True)

    df_final=df.drop(columns=["Label"])

    df_final.to_csv("apex_transactions.csv", index=False)
    print(f"Success! Generated {len(df_final)} transactions and saved to 'apex_transactions.csv'.\n")


if __name__=="__main__":
   generate_apex_data()