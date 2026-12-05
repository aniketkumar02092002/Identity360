
# Identity360 – AI-Powered Identity Lifecycle Management Platform

Identity360 is a Python-based Identity and Access Management (IAM) project that integrates with Microsoft Entra ID to automate identity lifecycle operations, detect potential identity risks, and generate AI-assisted security explanations.

The platform combines Microsoft Graph API, Python-based risk analysis, Streamlit, and locally hosted Ollama AI to provide identity monitoring and lifecycle management capabilities.

## Key Features

### 1. Identity Lifecycle Management

Identity360 supports the three main identity lifecycle operations:

- **Joiner:** Create new employee identities in Microsoft Entra ID.
- **Mover:** Update employee department and job title.
- **Leaver:** Disable employee accounts during employee exit.
- CSV-based input for lifecycle operations.
- Audit logging to record lifecycle activities and their execution status.

### 2. Identity Risk Detection

Identity360 uses a Python-based rule engine to identify potential identity risks.

| Risk | Detection Logic |
|---|---|
| Missing Department | Department attribute is empty |
| Missing Job Title | Job title attribute is empty |
| Disabled Account | User account is disabled |
| Inactive Account | Last successful sign-in was more than 90 days ago |
| Excessive Group Membership | More than 8 direct group memberships |
| Privileged Directory Role | Direct assignment of a monitored privileged directory role |

Each detected finding receives a risk score and severity classification.

Risk scores and severity levels are calculated by the Python engine using project-defined rules.

### 3. Privileged Access Monitoring

- Retrieve configured directory-role assignments through Microsoft Graph API.
- Identify users with direct assignments to monitored privileged roles.
- Display directory-role names and directory scopes.
- Highlight privileged identities in the Streamlit dashboard.

### 4. AI-Powered Risk Explanation

- Uses locally hosted Ollama AI for risk explanations.
- Explains risks detected by the Python risk engine.
- Generates suggested remediation actions.
- Validates AI responses before displaying them.
- Uses Python-generated fallback explanations when AI validation fails.

**Python remains the source of truth for risk scores, detected findings, and severity classifications.** AI is used only to explain the detected risks.

### 5. Interactive Dashboard

Built using Streamlit.

Dashboard capabilities include:

- Identity security overview.
- Total identity count.
- High, Medium, and Low risk metrics.
- Privileged identity overview.
- Identity search and severity filters.
- Privileged identity filtering.
- Group membership and directory-role details.
- AI-generated risk explanations.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic and risk analysis |
| Microsoft Entra ID | Identity directory |
| Microsoft Graph API | Identity, group membership, and directory-role retrieval |
| MSAL | Microsoft authentication |
| Streamlit | Interactive dashboard |
| Ollama | Local AI inference |
| Pandas | Data handling |
| CSV | Lifecycle input and audit logging |

## Installation and Setup

### Prerequisites

- Python 3.x
- Microsoft Entra ID development tenant
- Microsoft Entra application registration
- Ollama installed locally
- Microsoft Graph API permissions configured for the application

### 1. Clone the Repository

```bash
git clone https://github.com/aniketkumar02092002/Identity360.git
cd Identity360
```

Replace `Aniket Kumar G` with your GitHub username.

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add the following variables:

```env
TENANT_ID=your-tenant-id
CLIENT_ID=your-client-id
CLIENT_SECRET=your-client-secret
LAB_DOMAIN=your-tenant-domain.onmicrosoft.com
TEMP_PASSWORD=your-temporary-password
```

Use your own Microsoft Entra application credentials and development tenant details.

**Important:** Never upload `.env` files, actual credentials, access tokens, or passwords to GitHub.

### 5. Install the Ollama Model

Download the model used by Identity360:

```bash
ollama pull llama3.2:3b
```

Ensure Ollama is running locally before using AI-powered explanations.

### 6. Run Identity360

Start the Streamlit dashboard:

```bash
streamlit run dashboard.py
```

The Identity360 dashboard will open in your browser.

## Project Structure

```text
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
```

## Architecture Overview

The following diagram illustrates how Identity360 components interact with Microsoft Entra ID, Microsoft Graph API, the Python engine, and local AI.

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

### Architecture Workflow

1. Microsoft Entra ID stores identity and directory information.
2. Microsoft Graph API retrieves users, group memberships, and configured directory-role assignments.
3. The Python engine processes identity information using predefined risk-detection rules.
4. The Ollama model generates explanations for detected risks.
5. The response validator checks AI-generated explanations.
6. Python-generated fallback explanations are used when AI validation fails.
7. Streamlit presents identity information, risk findings, and AI explanations.
8. Audit logging records lifecycle activities and their execution status.

## Security Considerations

- Application credentials are stored in environment variables.
- `.env` files, secrets, tokens, and passwords must never be committed to GitHub.
- Microsoft Graph application permissions should follow the principle of least privilege.
- AI-generated recommendations are advisory and should be reviewed.
- Risk scores are project-defined heuristics and are not official Microsoft security scores.
- Lifecycle operations should be tested in a development environment before any production use.

## Current Project Scope and Limitations

- Tested against a Microsoft Entra development tenant.
- Current dashboard testing retrieves 10 sample identities.
- Group membership analysis uses direct group memberships.
- Group count alone does not establish excessive permissions.
- Privileged-role monitoring covers configured directory roles and direct user assignments.
- The current implementation does not provide complete tenant-wide privileged access discovery, including all eligible PIM assignments.
- The project is a demonstration prototype, not a production-ready IAM solution.

## Future Enhancements

- Complete tenant-wide identity inventory and pagination.
- Advanced privileged access monitoring, including eligible role assignments.
- Approval-based identity lifecycle workflows.
- Database-backed audit history.
- Advanced identity risk analytics.
- Automated mover and leaver workflow integration.
- Role-based dashboard access.

## Author

**Identity360 – AI-Powered Identity Lifecycle Management Platform**

Built using Python, Microsoft Entra ID, Microsoft Graph API, Streamlit, and Ollama AI.
#   I d e n t i t y 3 6 0  
 