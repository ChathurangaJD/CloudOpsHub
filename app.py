
from flask import Flask, render_template, jsonify
import socket
import platform
import psutil
import time

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "CloudOpsHub"
    })


@app.route("/api/system")
def system_info():
    return jsonify({
        "hostname": socket.gethostname(),
        "os": platform.system(),
        "python_version": platform.python_version()
    })


@app.route("/api/metrics")
def metrics():
    return jsonify({
        "cpu": psutil.cpu_percent(interval=0.2),
        "memory": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage("/").percent,
        "uptime": int(time.time() - psutil.boot_time())
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
