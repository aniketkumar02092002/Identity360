Identity360 -- AI-Powered Identity Lifecycle Management Platform
Identity360 is a Python-based Identity and Access Management (IAM)
prototype that integrates with Microsoft Entra ID to automate core
identity lifecycle tasks, identify potential identity risks, and provide
AI-assisted explanations.

The project brings together Microsoft Graph API, a Python-based risk
engine, Streamlit, and locally hosted Ollama AI to demonstrate how
identity operations and security monitoring can work together.
Project status: Demonstration prototype tested against a Microsoft
Entra development tenant. It is not intended for production use.

Table of Contents
- Overview
- Key Features
  - Identity Lifecycle
    Management
  - Identity Risk Detection
  - Privileged Access Monitoring
  - AI-Powered Risk Explanations
  - Interactive Dashboard
- Architecture
- Technology Stack
- Prerequisites
- Installation and Setup
- Project Structure
- Risk Scoring
- Security Considerations
- Current Scope and Limitations
- Future Enhancements
- Author
Overview
Identity360 demonstrates selected IAM capabilities across the identity
lifecycle:
- Joiner: Create employee identities.
- Mover: Update employee attributes when roles or departments
  change.
- Leaver: Disable accounts when employees leave.
- Risk monitoring: Identify selected identity hygiene and
  access-related risks.
- Privileged access visibility: Highlight users with monitored
  direct directory-role assignments.
- AI-assisted explanations: Translate detected findings into
  readable explanations and suggested remediation actions.
The application uses deterministic Python rules for risk detection.
Ollama AI is an explanatory layer and does not determine risk scores or
severity.
Key Features
1. Identity Lifecycle Management
Identity360 supports three core lifecycle operations:

  Operation    Purpose
  Joiner   Create new employee identities in Microsoft Entra ID
Mover    Update employee department and job title
Leaver   Disable employee accounts during an employee exit

Additional capabilities:
- CSV-based input for lifecycle operations.
- Audit logging of lifecycle activities and execution status.
- Separate scripts for running Joiner, Mover, and Leaver operations.
2. Identity Risk Detection
A Python-based rule engine evaluates selected identity attributes and
access information to identify potential risks.
  Risk finding                        Detection logic
  Missing Department                  Department attribute is empty

  Missing Job Title                   Job title attribute is empty

  Disabled Account                    User account is disabled

  Inactive Account                    Last successful sign-in was more
than 90 days ago

  Excessive Group Membership          More than 8 direct group
memberships
Privileged Directory Role           Direct assignment to a monitored
privileged directory role
Each finding receives a project-defined risk score and severity
classification.

Note: These rules are demonstration heuristics. They are not
official Microsoft risk scores, and a high group count alone does not
prove that an account has excessive permissions.
3. Privileged Access Monitoring
- Retrieves configured directory-role assignments through Microsoft
  Graph API.
- Identifies users with direct assignments to monitored privileged
  roles.
- Displays directory-role names and directory scopes where available.
- Highlights monitored privileged identities in the dashboard.
The current implementation focuses on configured directory roles and
direct user assignments. It does not provide complete privileged access
discovery, including all eligible Privileged Identity Management (PIM)
assignments.
4. AI-Powered Risk Explanations
Identity360 uses locally hosted Ollama to generate explanations for
findings detected by the Python risk engine.

The AI layer:
- Explains why a detected finding may matter.
- Suggests possible remediation actions.
- Validates AI responses before displaying them.
- Uses Python-generated fallback explanations if AI output fails
  validation.
Design principle: Python remains the source of truth for detected
findings, risk scores, and severity classifications. AI is used only to
explain those findings.
5. Interactive Dashboard
The dashboard is built with Streamlit and provides:
- Identity security overview.
- Total identity count.
- High, Medium, and Low risk metrics.
- Privileged identity overview.
- Identity search and severity filters.
- Privileged identity filtering.
- Group membership and directory-role details.
- AI-generated risk explanations.
Architecture
The following diagram shows the main components and their relationships.
```mermaid
flowchart TD
    A[Microsoft Entra ID] --> B[Microsoft Graph API]
    B --> C[Python Core Engine]

    C --> D[Joiner Automation]
    C --> E[Mover Automation]
    C --> F[Leaver Automation]

    C --> G[Identity Risk Analyzer]
    C --> H[Audit Logging]

    G --> I[Ollama Local AI]
    I --> J[AI Response Validator]
    J --> K[Python Fallback]

    G --> L[Streamlit Dashboard]
    J --> L
    K --> L

    L --> M[Identity Risk Overview]
    L --> N[Privileged Identity Monitoring]
    L --> O[AI Risk Explanations]
```
Architecture Workflow
1. Microsoft Entra ID stores identity and directory information.
2. Microsoft Graph API retrieves users, group memberships, and
   configured directory-role assignments.
3. The Python engine processes the retrieved information using
   predefined risk-detection rules.
4. Ollama generates natural-language explanations for detected risks.
5. The response validator checks AI-generated explanations before they
   are displayed.
6. Python-generated fallback explanations are used when AI output is
   unavailable or fails validation.
7. Streamlit presents identity information, risk findings, and
   explanations.
8. Audit logging records lifecycle activities and their execution
   status.
Technology Stack
  Technology                          Purpose
  Python                              Core application logic and risk
analysis

  Microsoft Entra ID                  Identity directory

  Microsoft Graph API                 User, group membership, and
directory-role data retrieval

  MSAL                                Microsoft authentication

  Streamlit                           Interactive dashboard

  Ollama                              Local AI inference

  Pandas                              Data handling
CSV                                 Lifecycle input and audit logging
Prerequisites
Before running the project, make sure you have:
- Python 3.x installed.
- A Microsoft Entra ID development tenant.
- An application registration in the development tenant.
- Required Microsoft Graph API permissions and admin consent, where
  applicable.
- Ollama installed locally.
- Git installed (if cloning the repository).
Use a development tenant and test accounts. Do not experiment with
lifecycle actions against production identities.
Installation and Setup
1. Clone the Repository
git clone https://github.com/aniketkumar02092002/Identity360.git
cd Identity360
2. Create and Activate a Virtual Environment
python -m venv venv
On Windows PowerShell:
.\venv\Scripts\Activate.ps1
3. Install Python Dependencies
pip install -r requirements.txt
4. Configure Environment Variables
Create a file named .env in the project root directory and add your
own development-tenant values:
TENANT_ID=your-tenant-id
CLIENT_ID=your-client-id
CLIENT_SECRET=your-client-secret
LAB_DOMAIN=your-tenant-domain.onmicrosoft.com
TEMP_PASSWORD=your-temporary-password
Replace each placeholder with the corresponding value from your own
Microsoft Entra app registration and development tenant.
Security warning: Never commit .env files, client secrets,
access tokens, or passwords to GitHub. Confirm that .env is included
in .gitignore before committing changes.

5. Install the Ollama Model
Pull the model used by the project:
ollama pull llama3.2:3b
Make sure the Ollama service is running locally before using AI-powered
explanations.
6. Run Identity360
From the project root, start the Streamlit dashboard:
streamlit run dashboard.py
Streamlit will display a local URL in the terminal. Open that URL in
your browser to access the dashboard.
Project Structure
Identity360/
│
├── ai/
│   ├── ollama_client.py
│   ├── response_validator.py
│   └── risk_analyzer.py
│
├── audit/
│   └── audit_logger.py
│
├── data/
│   ├── employees.csv
│   ├── mover_updates.csv
│   ├── leaver_employees.csv
│   └── identity360_audit.csv
│
├── entra/
│   └── graph_client.py
│
├── lifecycle/
│   ├── joiner.py
│   ├── mover.py
│   └── leaver.py
│
├── app.py
├── dashboard.py
├── config.py
├── run_joiner.py
├── run_mover.py
├── run_leaver.py
├── test_ai.py
├── test_role_assignments.py
├── requirements.txt
├── .gitignore
└── README.md
Risk Scoring
Risk scores and severity levels are calculated by the Python engine
using project-defined rules.
- Findings are detected using explicit conditions in the application.
- The risk engine assigns scores and severity classifications.
- The dashboard displays the resulting findings.
- Ollama provides explanations and possible remediation guidance only.
The scoring model is intended for learning and demonstration. It should
not be interpreted as a formal security assessment or a
Microsoft-provided scoring methodology.
Security Considerations
- Store application credentials in environment variables.
- Keep .env out of source control.
- Never publish passwords, client secrets, access tokens, or other
  credentials.
- Apply the principle of least privilege when configuring Microsoft
  Graph permissions.
- Use a dedicated development tenant and non-production test accounts.
- Review lifecycle actions and AI-generated recommendations before
  acting on them.
- Treat risk scores as project-defined indicators, not definitive
  proof of compromise or excessive access.
Current Scope and Limitations
The current prototype has the following boundaries:
- Tested against a Microsoft Entra development tenant.
- Current dashboard testing retrieves 10 sample identities.
- Group membership analysis uses direct group memberships.
- Group count alone does not establish excessive permissions.
- Privileged-role monitoring covers configured directory roles and
  direct user assignments.
- Complete tenant-wide privileged access discovery, including all
  eligible PIM assignments, is not implemented.
- The application is a demonstration prototype and is not
  production-ready.
Future Enhancements
Potential areas for further development include:
- Complete tenant-wide identity inventory with Microsoft Graph
  pagination.
- Expanded privileged access monitoring, including eligible role
  assignments.
- Approval-based identity lifecycle workflows.
- Database-backed audit history.
- More advanced identity risk analytics.
- Automated Mover and Leaver workflow integration.
- Role-based access control for the dashboard.
Author
Identity360 -- AI-Powered Identity Lifecycle Management Platform

Built using Python, Microsoft Entra ID, Microsoft Graph API, Streamlit,
and Ollama AI.

Repository:
github.com/aniketkumar02092002/Identity360
