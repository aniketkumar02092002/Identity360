
from ai.risk_analyzer import analyze_user
from entra.graph_client import get_user_groups

# Adele Vance's Entra ID
user = {
    "displayName": "Adele Vance",
    "department": "Retail",
    "jobTitle": "Retail Manager",
    "accountEnabled": True,
    "signInActivity": {
        "lastSuccessfulSignInDateTime": "2026-12-04T06:23:06Z"
    }
}

# Retrieve actual group memberships from Entra
groups = get_user_groups(
    "8316a417-e279-4291-a516-a22d28dd022f"
)

# Analyze identity risks
result = analyze_user(user, groups)

print("Identity360 - Group Risk Analysis")
print("---------------------------------")
print("Employee:", user["displayName"])
print("Total Groups:", len(groups))
print("Risk Score:", result["risk_score"])
print("Overall Severity:", result["overall_severity"])

print("\nDetected Risks:")

for risk in result["risks"]:
    print("Risk:", risk["risk"])
    print("Severity:", risk["severity"])
    print("Description:", risk["description"])
    print("Score:", risk["score"])
