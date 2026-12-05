
# -----------------------------------
# Identity360 - AI Response Validator
# -----------------------------------

def validate_ai_response(ai_response, risks, risk_score, severity):

    # 1. Check whether AI returned a response
    if not ai_response or not ai_response.strip():

        return {
            "valid": False,
            "message": "AI returned an empty response."
        }

    response = ai_response.lower()

    # 2. Check whether all detected risks are mentioned
    for risk in risks:

        risk_name = risk["risk"].lower()

        if risk_name not in response:

            return {
                "valid": False,
                "message": (
                    f"AI explanation is missing the detected risk: "
                    f"{risk['risk']}"
                )
            }

    # 3. Check for selected unsupported security claims
    unsupported_phrases = [
        "security requirement",
        "mandatory field",
        "required for compliance",
        "mfa is disabled",
        "mfa is missing",
        "password policy is missing",
        "monitoring is missing",
        "permissions are missing",
        "access controls are missing",
        "security policy is not enforced"
    ]

    for phrase in unsupported_phrases:

        if phrase in response:

            return {
                "valid": False,
                "message": (
                    f"Unsupported security claim detected: {phrase}"
                )
            }

    # 4. Validation successful
    return {
        "valid": True,
        "message": "AI response passed validation."
    }
