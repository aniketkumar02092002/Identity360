
from datetime import datetime, timezone, timedelta
from ai.risk_analyzer import analyze_user

# Create sample identity with a sign-in 120 days ago
old_sign_in = (
    datetime.now(timezone.utc) - timedelta(days=120)
).isoformat().replace("+00:00", "Z")

sample_user = {
    "displayName": "Inactive Test User",
    "userPrincipalName": "inactive.test@lodsm727413.onmicrosoft.com",
    "department": "IT",
    "jobTitle": "IT Engineer",
    "accountEnabled": True,
    "signInActivity": {
        "lastSuccessfulSignInDateTime": old_sign_in
    }
}

# Run Identity360 risk analysis
result = analyze_user(sample_user)

print("Identity360 - Inactive Account Test")
print("-----------------------------------")
print("Last Sign-in:", old_sign_in)
print("Risk Score:", result["risk_score"])
print("Overall Severity:", result["overall_severity"])

print("\nDetected Risks:")
for risk in result["risks"]:
    print("Risk:", risk["risk"])
    print("Description:", risk["description"])
    print("Score:", risk["score"])
