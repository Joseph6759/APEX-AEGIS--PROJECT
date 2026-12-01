# AML---FINANCIAL--CRIME-ENGINE
# AML Financial Crime Investigation Engine

A full-stack Python and SQL application designed to detect, investigate, and report financial crimes (AML) in a simulated banking environment.

## 🛠️ Technologies Used
* **Python (Pandas, NumPy):** Data generation and manipulation.
* **SQLite & SQL:** Forensic database investigation.
* **Scikit-Learn:** Unsupervised Machine Learning (Isolation Forest) for anomaly detection.
* **Flask & HTML/CSS:** Interactive web dashboard for compliance officers.
* **Plotly:** 3D Geospatial threat mapping.
* **FPDF:** Automated PDF case dossier generation.

## 🚀 Key Features
1. **Synthetic Data Generation:** Generates 10,000+ transactions with injected criminal patterns (Smurfing, Rapid Movement).
2. **SQL Detective:** Uses advanced SQL `JOIN`s and `HAVING` clauses to catch structuring and mule accounts.
3. **AI Anomaly Detection:** Uses Isolation Forest to catch anomalies without predefined rules.
4. **Web Dashboard:** Allows compliance officers to view alerts, block customers, and download PDF reports.

## ⚙️ How to Run
1. `pip install -r requirements.txt`
2. `python aml_generator.py`
3. `python aml_sql.py`
4. `python aml_ai.py`
5. `python app.py`
6. Open `http://127.0.0.1:5000` in your browser.
