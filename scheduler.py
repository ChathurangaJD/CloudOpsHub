import os
import json
import time
import logging
import urllib.request

API_URL = os.getenv(
    "MONITORING_API_URL",
    "http://127.0.0.1:5001/api/report"
)

INTERVAL = int(
    os.getenv("MONITORING_INTERVAL", "60")
)

if INTERVAL < 1:
    raise ValueError("Interval must be positive")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


def generate_report():
    try:
        request = urllib.request.Request(
            API_URL,
            method="POST"
        )

        with urllib.request.urlopen(
            request,
            timeout=90
        ) as response:
            result = json.loads(response.read())

        logging.info(
            "Report uploaded: %s",
            result["report_key"]
        )

        logging.info(
            "CPU: %s%% | RAM: %s%%",
            result["metrics"]["cpu"],
            result["metrics"]["memory"]
        )

        logging.info(
            "Alerts generated: %s",
            len(result["alerts"])
        )

    except Exception as error:
        logging.error(
            "Monitoring failed: %s", error
        )


def run_scheduler():
    logging.info("CloudOpsHub Scheduler started")
    logging.info("Interval: %s seconds", INTERVAL)

    try:
        while True:
            generate_report()
            time.sleep(INTERVAL)

    except KeyboardInterrupt:
        logging.info("Scheduler stopped")


if __name__ == "__main__":
    run_scheduler()
