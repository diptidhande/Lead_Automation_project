**Lead Automation Assignment**

**Junior Business Process Automation Engineer**

**Overview**

This project automates the daily lead processing workflow for a sales team.
The automation includes data cleanup, mock CRM integration, mock email automation, workflow orchestration using n8n, and summary reporting.

The solution focuses on logical flow, scripting, error handling, and documentation, as required by the assignment.
UI, real credentials, and production infrastructure are intentionally avoided.

**Project Structure**
lead-automation/
│
├── data/
│   ├── leads.xlsx
│   └── cleaned_leads.xlsx
│
├── reports/
│   └── summary_report.json
│
├── scripts/
│   └── process_leads.py
│
├── logs/
│   └── automation.log
│
├── n8n/
│   └── workflow_screenshot.png
│
├── requirements.txt
└── README.md

**Task 1: Data Cleanup (Python)**

- Remove duplicate leads based on email

- Trim extra spaces from all string fields

- Skip records with missing email

- Generate a cleaned Excel file

* Implementation

- Used pandas to read leads.xlsx

- Trimmed whitespace from text columns

- Dropped rows where Email is missing

- Removed duplicate records using email as a unique key

- Saved output to data/cleaned_leads.xlsx

* Warning Encountered
- FutureWarning: DataFrame.applymap has been deprecated


* Reason:
- applymap() is being deprecated in future pandas versions.

* Impact:
- No functional impact on current execution.

* Resolution:
- Documented as non-blocking. Can be refactored using column-wise .map() if needed.

**Task 2: CRM Integration (Mocked)**
- Initial Attempt

Attempted to simulate CRM updates using HTTP requests

- Errors Encountered
Error 1: Timestamp not JSON serializable
CRM error: Object of type Timestamp is not JSON serializable


- Cause:
Pandas Timestamp objects cannot be directly serialized into JSON.

- Resolution:
Converted date fields to string before processing.

- Error 2: HTTP 403 Forbidden
CRM status code: 403

- Cause:

Dummy endpoint restrictions

No authentication (expected for mock services)

Final Implementation (Accepted Approach)

CRM integration is mocked using local logging instead of real HTTP calls.

Each successfully processed lead is logged in:

logs/automation.log


This simulates successful CRM ingestion without external dependencies or credentials.

**Task 3: Email Automation (Mocked)**
- Objective

Send a welcome email to each successfully processed lead.

- Implementation

Email sending is simulated via logging

Email events are written to:

logs/automation.log

Reason for Mocking

Avoids real email credentials

Prevents hardcoded secrets (explicit red flag)

Fully compliant with assignment instructions

**Task 4: Workflow Orchestration (n8n)**
- Environment Used

n8n Cloud

- Challenges Encountered
Missing “Execute Command” Node

Removed in newer n8n versions for security reasons

HTTP Request Node Error
The service refused the connection - perhaps it is offline


- Root Cause:

n8n Cloud cannot access localhost

Local Python scripts are not reachable from cloud workflows

Sandbox and firewall restrictions

This is expected behavior and not a configuration issue.

- Final n8n Workflow Design

n8n is used as an orchestration and monitoring layer, not for direct execution of Python scripts.

Nodes Used
     |
Manual Trigger
    |
Edit Fields (replacement for Set node)
     |
IF
     |
Edit Fields
      
- Purpose

Trigger the automation process

Track execution status

Log success or failure

A workflow execution screenshot is included in:

n8n/workflow_screenshot.png

**Design Justification**

Due to cloud execution and security restrictions, direct execution of local Python scripts from n8n was not feasible.

In a real production setup:

Python automation would run as a hosted service or scheduled job

n8n would trigger it via HTTP or messaging systems

This design reflects real-world automation architectures.

**Task 5: Reporting**
- Summary Report

A summary report is generated after processing all leads.

- File:

reports/summary_report.json

Metrics Included

Total leads processed

Duplicate leads removed

Successfully processed leads

Failed or skipped records

- Logging

All major automation events are logged in:

logs/automation.log


**Errors Faced & Resolutions**
- Issue	Cause	Resolution
Timestamp not JSON serializable	Pandas Timestamp object	Converted to string
HTTP 403 from CRM	Restricted dummy endpoint	Replaced with local logging
n8n cannot access localhost	Cloud sandbox restriction	Orchestration-only workflow
Set node missing	Node renamed	Used Edit Fields
Execute Command missing	Security removal	Documented limitation
Design Decisions

Python handles core automation logic

CRM and email steps are mocked to avoid credentials

n8n used only for orchestration and monitoring

Limitations documented transparently

Emphasis on clarity, logic, and explainability

Possible Improvements & Scaling

Deploy Python automation as a REST API

Use message queues for decoupling

Replace file-based logging with database storage

Add retry logic and alerting

Containerize automation using Docker

