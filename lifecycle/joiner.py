
import pandas as pd

from config import LAB_DOMAIN, TEMP_PASSWORD
from entra.graph_client import user_exists, create_user
from audit.audit_logger import log_activity


def process_joiners():

    employees = pd.read_csv("data/employees.csv")

    for _, employee in employees.iterrows():

        upn = employee["userPrincipalName"].strip().lower()

        # Validate tenant domain
        if upn.rpartition("@")[2] != LAB_DOMAIN:

            print(f"Invalid tenant domain: {upn}")

            log_activity(
                "JOINER",
                upn,
                "REJECTED",
                "Invalid tenant domain"
            )
            continue

        # Check duplicate account
        try:
            if user_exists(upn):

                print(f"User already exists: {upn}")

                log_activity(
                    "JOINER",
                    upn,
                    "SKIPPED",
                    "User already exists"
                )
                continue

        except Exception:
            log_activity(
                "JOINER",
                upn,
                "FAILED",
                "Unable to check existing user"
            )
            print(f"Unable to check user: {upn}")
            continue

        # Prepare Entra user details
        user_data = {
            "accountEnabled": True,
            "displayName": (
                f"{employee['firstName']} {employee['lastName']}"
            ),
            "mailNickname": upn.split("@")[0],
            "userPrincipalName": upn,
            "department": employee["department"],
            "jobTitle": employee["jobTitle"],
            "passwordProfile": {
                "forceChangePasswordNextSignIn": True,
                "password": TEMP_PASSWORD
            }
        }

        try:
            result = create_user(user_data)

            print("User created successfully!")
            print("Name:", result["displayName"])
            print("UPN:", result["userPrincipalName"])

            log_activity(
                "JOINER",
                upn,
                "SUCCESS",
                "Employee account created in Entra ID"
            )

        except Exception:
            print(f"Failed to create user: {upn}")

            log_activity(
                "JOINER",
                upn,
                "FAILED",
                "Microsoft Graph user creation failed"
            )
