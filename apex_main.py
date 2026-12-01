from apex_sql_investigation import investigate_apex
from apex_ai import run_apex_ai
from apex_network import generate_network
from apex_analytics import run_analytics
from apex_excel import generate_excel_report

def run_all():
    print("=========================================")
    print("APEX GLOBAL IMPORTS: FULL INVESTIGATION")
    print("=========================================\n")
    investigate_apex()
    run_apex_ai()
    generate_network()
    run_analytics()
    generate_excel_report()
    print("=========================================")
    print("INVESTIGATION COMPLETE. EVIDENCE READY.")
    print("=========================================")

if __name__ == "__main__":
    run_all()