
import csv
from pathlib import Path

from entra.graph_client import get_user_by_upn, update_user
from audit.audit_logger import log_activity

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Leaver CSV file
CSV_FILE = BASE_DIR / "data" / "leaver_employees.csv"


def process_leavers():

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for employee in reader:

            upn = employee["userPrincipalName"].strip()
            reason = employee["reason"].strip()

            print(f"\nProcessing leaver: {upn}")

            try:
                user = get_user_by_upn(upn)

                if not user:
                    print("User not found in Entra.")
                    log_activity("LEAVER", upn, "NOT_FOUND", reason)
                    continue

                update_user(
                    user["id"],
                    {"accountEnabled": False}
                )

                print("Employee account disabled successfully!")

                log_activity(
                    "LEAVER",
                    upn,
                    "SUCCESS",
                    f"Account disabled. Reason: {reason}"
                )

            except Exception as error:

                print(f"Error disabling account: {error}")

                log_activity(
                    "LEAVER",
                    upn,
                    "FAILED",
                    str(error)
                )
