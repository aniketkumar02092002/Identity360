
from entra.graph_client import (
    get_users,
    get_user_groups,
    get_directory_role_assignments
)

from ai.risk_analyzer import analyze_user
from ai.ollama_client import ask_ai


def main():

    print("Identity360 - AI Identity Risk Analysis")

    # Step 1: Retrieve Entra users
    users = get_users()

    print("\nRetrieving directory role assignments...")

    # Step 2: Retrieve role assignments once
    try:
        all_role_assignments = get_directory_role_assignments()
        role_status = "Available"

    except Exception as error:
        all_role_assignments = None
        role_status = f"Unavailable: {error}"

    print("Role Assignment Status:", role_status)

    print("\nAnalysing Entra identities...\n")

    # Step 3: Analyse each user
    for user in users:

        user_id = user["id"]

        # Retrieve group memberships
        try:
            groups = get_user_groups(user_id)
            group_status = "Available"

        except Exception as error:
            groups = None
            group_status = f"Unavailable: {error}"

        # Match direct role assignments to this user
        if all_role_assignments is not None:

            user_roles = [
                role for role in all_role_assignments
                if role["principal_id"] == user_id
            ]

        else:
            user_roles = None

        # Step 4: Run Python risk engine
        result = analyze_user(
            user,
            groups,
            user_roles
        )

        # Step 5: Prepare AI prompt
        prompt = f"""
You are an IAM security analyst working with Identity360.

Explain ONLY the risks detected by the Python risk engine.

Identity:
Name: {user.get("displayName")}
Department: {user.get("department")}
Job Title: {user.get("jobTitle")}
Account Enabled: {user.get("accountEnabled")}

Group Information:
Retrieval Status: {group_status}
Total Groups: {len(groups) if groups is not None else "Unknown"}

Directory Role Information:
Retrieval Status: {role_status}
Direct Role Assignments: {
    ", ".join(role["role_name"] for role in user_roles)
    if user_roles is not None and user_roles
    else "None detected or unavailable"
}

Python Risk Score: {result["risk_score"]}/100
Python Severity: {result["overall_severity"]}

Detected Risks:
{result["risks"]}

STRICT RULES:
1. Explain only risks detected by Python.
2. Never invent additional security risks.
3. Do not assume MFA or other security controls are missing.
4. Group count alone does not prove excessive permissions.
5. A direct directory role assignment should be reviewed
   for business necessity.
6. Never claim that a role assignment is unauthorized.
7. Never change the Python risk score or severity.
8. If no risks are detected, state:
   "No risks detected by the Identity360 rule engine."

Provide a concise explanation and remediation.
"""

        # Step 6: Generate AI explanation only when risks exist
        if result["risks"]:

            try:
                ai_analysis = ask_ai(prompt)

            except Exception as error:
                ai_analysis = f"AI analysis unavailable: {error}"

        else:
            ai_analysis = (
                "No risks detected by the Identity360 rule engine."
            )

        # Step 7: Display identity information
        print("\n-----------------------------")
        print("Name:", user.get("displayName"))
        print("Email:", user.get("userPrincipalName"))
        print("Department:", user.get("department"))
        print("Job Title:", user.get("jobTitle"))
        print("Enabled:", user.get("accountEnabled"))

        # Step 8: Display group information
        print("\nGroup Membership Analysis:")

        if groups is not None:

            print("Total Groups:", len(groups))

            for group in groups:
                print("-", group.get("displayName"))

        else:
            print("Group information unavailable:", group_status)

        # Step 9: Display directory roles
        print("\nDirectory Role Analysis:")

        if user_roles is None:
            print("Role information unavailable:", role_status)

        elif user_roles:

            for role in user_roles:
                print("Role:", role["role_name"])
                print("Scope:", role["directory_scope_id"])

        else:
            print("No monitored direct role assignments detected.")

        # Step 10: Display Python risk analysis
        print("\nRisk Score:", result["risk_score"], "/ 100")
        print("Overall Severity:", result["overall_severity"])

        if result["risks"]:

            print("\nRisks Detected:")

            for risk in result["risks"]:

                print("Risk:", risk["risk"])
                print("Severity:", risk["severity"])
                print("Description:", risk["description"])
                print("Score:", risk["score"])

                if risk.get("role_name"):
                    print("Directory Role:", risk["role_name"])

                print()

        else:
            print("\nNo risks detected.")

        # Step 11: Display AI explanation
        print("\nAI Risk Analysis:")
        print(ai_analysis)

    print("\nIdentity360 Risk Analysis Completed.")


if __name__ == "__main__":
    main()
