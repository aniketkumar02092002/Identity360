
import csv
from pathlib import Path
from datetime import datetime, timezone

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Audit log file
LOG_FILE = BASE_DIR / "data" / "identity360_audit.csv"


def log_activity(action, employee, status, details=""):

    file_exists = LOG_FILE.exists()

    with open(LOG_FILE, "a", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        # Create headers only once
        if not file_exists:
            writer.writerow([
                "timestamp",
                "action",
                "employee",
                "status",
                "details"
            ])

        writer.writerow([
            datetime.now(timezone.utc).isoformat(),
            action,
            employee,
            status,
            details
        ])

    print(f"[AUDIT] {action} | {employee} | {status}")
