import os
import socket
import psycopg2
from flask import Flask, jsonify

app = Flask(__name__)

def db_connection():
    return psycopg2.connect(
        host=os.environ.get("DB_HOST", "192.168.56.21"),
        dbname=os.environ.get("DB_NAME", "appdb"),
        user=os.environ.get("DB_USER", "appuser"),
        password=os.environ.get("DB_PASSWORD", ""),
        connect_timeout=3,
    )

@app.route("/")
def index():
    try:
        conn = db_connection()
        cur = conn.cursor()
        cur.execute("SELECT version();")
        version = cur.fetchone()[0]
        conn.close()
        db_status = "connected"
    except Exception as e:
        version = str(e)
        db_status = "FAILED"
    return (
        f"<h1>Flask demo app</h1>"
        f"<p>Served by: <b>{socket.gethostname()}</b></p>"
        f"<p>Database: <b>{db_status}</b></p>"
        f"<p>{version}</p>"
    )

@app.route("/health")
def health():
    return jsonify(status="ok", host=socket.gethostname())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
