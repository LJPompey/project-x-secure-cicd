import ipaddress
import os
import sqlite3
import subprocess
from flask import Flask, jsonify, request

app = Flask(__name__)

# FIX 1: Load secrets from environment variables instead of hardcoding
AWS_ACCESS_KEY_ID = os.environ.get("AWS_ACCESS_KEY_ID")

@app.route("/ping")
def ping():
    # FIX 2: Validate IP input and avoid shell=True to prevent OS Command Injection
    host = request.args.get("host", "127.0.0.1")
    try:
        validated_ip = str(ipaddress.ip_address(host))
    except ValueError:
        return jsonify({"error": "Invalid IP address"}), 400

    output = subprocess.check_output(
        ["ping", "-c", "1", validated_ip],
        shell=False,
        text=True
    )
    return jsonify({"result": output})

@app.route("/user")
def get_user():
    # FIX 3: Use parameterized SQL queries to prevent SQL Injection
    username = request.args.get("username", "")
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (username TEXT)")
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    return jsonify({"users": cursor.fetchall()})

if __name__ == "__main__":
    host = os.environ.get("FLASK_HOST", "127.0.0.1")
    app.run(host=host, port=5000)
