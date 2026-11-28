import os
import sqlite3
import subprocess
from flask import Flask, request

app = Flask(__name__)

# FLAW 1 (Gitleaks): Hardcoded fake AWS Access Key for testing
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"

@app.route("/ping")
def ping():
    # FLAW 2 (Semgrep SAST): OS Command Injection via shell=True
    host = request.args.get("host", "127.0.0.1")
    output = subprocess.check_output(f"ping -c 1 {host}", shell=True)
    return output

@app.route("/user")
def get_user():
    # FLAW 3 (Semgrep SAST): SQL Injection via string formatting
    username = request.args.get("username", "")
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return str(cursor.fetchall())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
