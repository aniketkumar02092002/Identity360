
import pandas as pd

from config import LAB_DOMAIN
from entra.graph_client import get_user_by_upn, update_user
from audit.audit_logger import log_activity


def process_movers():

    employees = pd.read_csv("data/mover_updates.csv")

    for _, employee in employees.iterrows():

        upn = employee["userPrincipalName"].strip().lower()

        # Validate tenant domain
        if upn.rpartition("@")[2] != LAB_DOMAIN:

            print(f"Invalid tenant domain: {upn}")

            log_activity(
                "MOVER",
                upn,
                "REJECTED",
                "Invalid tenant domain"
            )
            continue

        try:

            # Find existing employee
            user = get_user_by_upn(upn)

            if not user:

                print(f"User not found: {upn}")

                log_activity(
                    "MOVER",
                    upn,
                    "NOT_FOUND",
                    "Employee does not exist in Entra ID"
                )
                continue

            # Prepare updated attributes
            updates = {
                "department": employee["department"],
                "jobTitle": employee["jobTitle"]
            }

            # Update Entra user
            update_user(user["id"], updates)

            print("Employee updated successfully!")
            print("UPN:", upn)
            print("New Department:", employee["department"])
            print("New Job Title:", employee["jobTitle"])

            log_activity(
                "MOVER",
                upn,
                "SUCCESS",
                "Department and job title updated"
            )

        except Exception:
            
            print(f"Failed to update employee: {upn}")

            log_activity(
                "MOVER",
                upn,
                "FAILED",
                "Microsoft Graph update failed"
            )
