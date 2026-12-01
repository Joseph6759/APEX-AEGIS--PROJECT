import sqlite3
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import PatternFill, Font

def generate_excel_report():
    print("--- [BONUS] GENERATING EXCEL CASE REPORT ---")
    conn = sqlite3.connect("apex_investigation.db")
  
    df = pd.read_sql_query("SELECT * FROM Transactions WHERE Amount > 50000", conn)
    conn.close()

    wb = Workbook()
    ws = wb.active
    ws.title = "Suspicious Activity"

  
    headers = list(df.columns)
    ws.append(headers)
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(start_color="FF0000", end_color="FF0000", fill_type="solid")

    
    for row in df.itertuples(index=False):
        ws.append(row)

    wb.save("Apex_Investigation_Report.xlsx")
    print("Success! Report saved as 'Apex_Investigation_Report.xlsx'")

if __name__ == "__main__":
    generate_excel_report()