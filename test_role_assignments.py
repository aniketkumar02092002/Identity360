
import requests

from config import GRAPH_URL
from entra.graph_client import get_access_token


def main():

    token = get_access_token()

    headers = {
        "Authorization": f"Bearer {token}"
    }

    roles = {
        "62e90394-69f5-4237-9190-012177145e10": "Global Administrator",
        "29232cdf-9323-42fd-ade2-1d097af3e4de": "Exchange Administrator"
    }

    url = f"{GRAPH_URL}/roleManagement/directory/roleAssignments"

    response = requests.get(
        url,
        headers=headers,
        timeout=30
    )

    response.raise_for_status()

    assignments = response.json().get("value", [])

    print("\nIdentity360 - Directory Role Assignments")
    print("Total assignments:", len(assignments))

    for assignment in assignments:

        principal_id = assignment["principalId"]

        principal_response = requests.get(
            f"{GRAPH_URL}/directoryObjects/{principal_id}",
            headers=headers,
            timeout=30
        )

        if principal_response.status_code != 200:
            print("\nPrincipal lookup failed:", principal_id)
            print("HTTP Status:", principal_response.status_code)
            continue

        principal = principal_response.json()

        role_name = roles.get(
            assignment["roleDefinitionId"],
            assignment["roleDefinitionId"]
        )

        print("\nRole:", role_name)
        print("Principal:", principal.get("displayName"))
        print("Type:", principal.get("@odata.type"))
        print("UPN:", principal.get("userPrincipalName"))
        print("ID:", principal_id)


if __name__ == "__main__":
    main()
