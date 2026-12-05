
from datetime import datetime, timezone


INACTIVE_DAYS = 90
EXCESSIVE_GROUP_THRESHOLD = 8
PRIVILEGED_ROLE_SCORE = 50


def analyze_user(user, groups=None, directory_roles=None):

    risks = []
    risk_score = 0

    department = user.get("department")
    job_title = user.get("jobTitle")
    account_enabled = user.get("accountEnabled")

    # Rule 1: Missing Department
    if not department or not department.strip():

        risks.append({
            "risk": "Missing Department",
            "severity": "Medium",
            "description": "Employee has no department assigned.",
            "score": 30
        })

        risk_score += 30

    # Rule 2: Missing Job Title
    if not job_title or not job_title.strip():

        risks.append({
            "risk": "Missing Job Title",
            "severity": "Low",
            "description": "Employee has no job title assigned.",
            "score": 15
        })

        risk_score += 15

    # Rule 3: Disabled Account
    if account_enabled is False:

        risks.append({
            "risk": "Disabled Account",
            "severity": "Low",
            "description": (
                "Account is disabled. Verify that this matches "
                "the employee's status."
            ),
            "score": 10
        })

        risk_score += 10

    # Rule 4: Inactive Account
    sign_in_activity = user.get("signInActivity") or {}

    last_sign_in = sign_in_activity.get(
        "lastSuccessfulSignInDateTime"
    )

    if account_enabled is True and last_sign_in:

        last_sign_in_date = datetime.fromisoformat(
            last_sign_in.replace("Z", "+00:00")
        )

        current_date = datetime.now(timezone.utc)

        inactive_days = (
            current_date - last_sign_in_date
        ).days

        if inactive_days > INACTIVE_DAYS:

            risks.append({
                "risk": "Inactive Account",
                "severity": "Medium",
                "description": (
                    f"No successful sign-in for {inactive_days} days."
                ),
                "score": 40
            })

            risk_score += 40

    # Rule 5: Excessive Group Membership
    # Skip this rule if group retrieval failed.
    if groups is not None:

        group_count = len(groups)

        if group_count > EXCESSIVE_GROUP_THRESHOLD:

            risks.append({
                "risk": "Excessive Group Membership",
                "severity": "High",
                "description": (
                    f"User belongs to {group_count} groups. "
                    "Review group memberships to identify unnecessary access."
                ),
                "score": 40
            })

            risk_score += 40

    # Rule 6: Privileged Directory Role Assignment
    # Only direct user assignments are passed to this function.
    if directory_roles is not None:

        for role in directory_roles:

            role_name = role.get(
                "role_name",
                "Unknown Directory Role"
            )

            risks.append({
                "risk": "Privileged Directory Role Assignment",
                "severity": "High",
                "description": (
                    f"User has a direct {role_name} directory role assignment. "
                    "Review whether this privileged access is required."
                ),
                "score": PRIVILEGED_ROLE_SCORE,
                "role_name": role_name,
                "assignment_id": role.get("assignment_id"),
                "directory_scope_id": role.get("directory_scope_id")
            })

            risk_score += PRIVILEGED_ROLE_SCORE

    # Calculate overall severity
    if directory_roles:

        # Any detected direct privileged role makes overall severity High.
        overall_severity = "High"

    elif risk_score >= 60:

        overall_severity = "High"

    elif risk_score >= 30:

        overall_severity = "Medium"

    else:

        overall_severity = "Low"

    return {
        "risks": risks,
        "risk_score": min(risk_score, 100),
        "overall_severity": overall_severity
    }
