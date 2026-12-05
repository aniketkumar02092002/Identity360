
import msal
import requests

from config import (
    CLIENT_ID,
    CLIENT_SECRET,
    AUTHORITY,
    GRAPH_URL
)


ROLE_DEFINITIONS = {
    "62e90394-69f5-4237-9190-012177145e10": "Global Administrator",
    "29232cdf-9323-42fd-ade2-1d097af3e4de": "Exchange Administrator"
}


def get_access_token():

    app = msal.ConfidentialClientApplication(
        CLIENT_ID,
        authority=AUTHORITY,
        client_credential=CLIENT_SECRET
    )

    result = app.acquire_token_for_client(
        scopes=["https://graph.microsoft.com/.default"]
    )

    if "access_token" in result:
        return result["access_token"]

    raise Exception(
        f"Authentication failed: {result.get('error_description')}"
    )


def get_users():

    token = get_access_token()

    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = requests.get(
        f"{GRAPH_URL}/users",
        headers=headers,
        params={
            "$select": (
                "id,"
                "displayName,"
                "userPrincipalName,"
                "department,"
                "jobTitle,"
                "accountEnabled,"
                "signInActivity"
            ),
            "$top": 10
        },
        timeout=30
    )

    response.raise_for_status()

    return response.json()["value"]


def get_user_groups(user_id):

    token = get_access_token()

    headers = {
        "Authorization": f"Bearer {token}"
    }

    url = f"{GRAPH_URL}/users/{user_id}/memberOf"

    groups = []

    while url:

        response = requests.get(
            url,
            headers=headers,
            params={
                "$select": (
                    "id,"
                    "displayName,"
                    "securityEnabled,"
                    "mailEnabled,"
                    "groupTypes"
                )
            } if url.endswith("/memberOf") else None,
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        for item in data.get("value", []):

            if item.get("@odata.type") == "#microsoft.graph.group":

                groups.append({
                    "id": item.get("id"),
                    "displayName": item.get("displayName"),
                    "securityEnabled": item.get("securityEnabled"),
                    "mailEnabled": item.get("mailEnabled"),
                    "groupTypes": item.get("groupTypes", [])
                })

        url = data.get("@odata.nextLink")

    return groups


def get_directory_role_assignments():

    token = get_access_token()

    headers = {
        "Authorization": f"Bearer {token}"
    }

    url = f"{GRAPH_URL}/roleManagement/directory/roleAssignments"

    assignments = []

    while url:

        response = requests.get(
            url,
            headers=headers,
            params={
                "$select": (
                    "id,"
                    "principalId,"
                    "roleDefinitionId,"
                    "directoryScopeId"
                )
            } if url.endswith("/roleAssignments") else None,
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        for item in data.get("value", []):

            role_definition_id = item.get("roleDefinitionId")

            # Keep only the roles currently monitored by Identity360.
            if role_definition_id in ROLE_DEFINITIONS:

                assignments.append({
                    "assignment_id": item.get("id"),
                    "principal_id": item.get("principalId"),
                    "role_definition_id": role_definition_id,
                    "role_name": ROLE_DEFINITIONS[role_definition_id],
                    "directory_scope_id": item.get("directoryScopeId")
                })

        url = data.get("@odata.nextLink")

    return assignments


def user_exists(upn):

    token = get_access_token()

    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = requests.get(
        f"{GRAPH_URL}/users",
        headers=headers,
        params={
            "$filter": f"userPrincipalName eq '{upn}'",
            "$select": "id,userPrincipalName"
        },
        timeout=30
    )

    response.raise_for_status()

    return len(response.json()["value"]) > 0


def create_user(employee):

    token = get_access_token()

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    response = requests.post(
        f"{GRAPH_URL}/users",
        headers=headers,
        json=employee,
        timeout=30
    )

    response.raise_for_status()

    return response.json()


def get_user_by_upn(upn):

    token = get_access_token()

    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = requests.get(
        f"{GRAPH_URL}/users",
        headers=headers,
        params={
            "$filter": f"userPrincipalName eq '{upn}'",
            "$select": "id,userPrincipalName"
        },
        timeout=30
    )

    response.raise_for_status()

    users = response.json()["value"]

    return users[0] if users else None


def update_user(user_id, updates):

    token = get_access_token()

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    response = requests.patch(
        f"{GRAPH_URL}/users/{user_id}",
        headers=headers,
        json=updates,
        timeout=30
    )

    response.raise_for_status()

    return True
