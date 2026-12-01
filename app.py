from flask import Flask, render_template, jsonify, send_file
from flask_cors import CORS
import subprocess
import os
import re

app = Flask(__name__)
CORS(app) 

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/run-sql')
def run_sql():
    try:
        result = subprocess.run(["python", "apex_sql_investigation.py"], capture_output=True, text=True, timeout=30)
        if result.returncode != 0:
            return jsonify({"status": "error", "output": f"Error:\n{result.stderr}"})
        clean_output = re.sub(r'\x1b\[[0-9;]*m', '', result.stdout)
        return jsonify({"status": "success", "output": clean_output})
    except Exception as e:
        return jsonify({"status": "error", "output": str(e)})

@app.route('/api/run-ai')
def run_ai():
    try:
        result = subprocess.run(["python", "apex_ai.py"], capture_output=True, text=True, timeout=60)
        if result.returncode != 0:
            return jsonify({"status": "error", "output": f"Error:\n{result.stderr}"})
        clean_output = re.sub(r'\x1b\[[0-9;]*m', '', result.stdout)
        return jsonify({"status": "success", "output": clean_output})
    except Exception as e:
        return jsonify({"status": "error", "output": str(e)})

@app.route('/api/download-report')
def download_report():
    try:
        subprocess.run(["python", "apex_excel.py"], capture_output=True, text=True, timeout=30)
        path = "Apex_Investigation_Report.xlsx"
        if os.path.exists(path):
            return send_file(path, as_attachment=True)
        return jsonify({"status": "error", "message": "File not found"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

if __name__ == '__main__':
    app.run(debug=True, port=5000)