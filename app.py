import ipaddress
import os
import socket
import sqlite3
from flask import Flask, jsonify, request

app = Flask(__name__)

AWS_ACCESS_KEY_ID = os.environ.get("AWS_ACCESS_KEY_ID")

@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    try:
        validated_ip = str(ipaddress.ip_address(host))
    except ValueError:
        return jsonify({"error": "Invalid IP address"}), 400

    try:
        with socket.create_connection((validated_ip, 80), timeout=2):
            return jsonify({"host": validated_ip, "status": "reachable"})
    except OSError:
        return jsonify({"host": validated_ip, "status": "unreachable"})

@app.route("/user")
def get_user():
    username = request.args.get("username", "")
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (username TEXT)")
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    return jsonify({"users": cursor.fetchall()})

if __name__ == "__main__":
    host = os.environ.get("FLASK_HOST", "127.0.0.1")
    app.run(host=host, port=5000)
