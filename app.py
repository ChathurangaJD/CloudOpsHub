from flask import Flask, render_template, jsonify
import socket
import platform
import psutil
import time
import os

app = Flask(__name__)

CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80


def collect_metrics():
    return {
        "cpu": psutil.cpu_percent(interval=0.2),
        "memory": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage("/").percent,
        "uptime": int(time.time() - psutil.boot_time())
    }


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
    return jsonify(collect_metrics())


@app.route("/api/report", methods=["POST"])
def generate_report():

    if os.getenv("CLOUD_INTEGRATION_ENABLED") != "true":
        return jsonify({
            "status": "disabled",
            "message": "Cloud integration is disabled"
        }), 503

    try:
        from cloud_service import upload_report, send_alert

        data = collect_metrics()
        report_key = upload_report(data)
        alerts = []

        if data["cpu"] >= CPU_THRESHOLD:
            message_id = send_alert(
                "High CPU Usage",
                data["cpu"]
            )
            alerts.append({
                "type": "CPU",
                "message_id": message_id
            })

        if data["memory"] >= MEMORY_THRESHOLD:
            message_id = send_alert(
                "High Memory Usage",
                data["memory"]
            )
            alerts.append({
                "type": "Memory",
                "message_id": message_id
            })

        return jsonify({
            "status": "success",
            "metrics": data,
            "report_key": report_key,
            "alerts": alerts
        }), 201

    except Exception:
        app.logger.exception("Cloud integration failed")

        return jsonify({
            "status": "error",
            "message": "Cloud integration failed"
        }), 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
