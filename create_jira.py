import json
import os
from jira import JIRA

# Jira Configuration
JIRA_URL = "https://reddy12sunny.atlassian.net"
EMAIL = "reddy12sunny@gmail.com"
API_TOKEN = os.getenv("JIRA_API_TOKEN")

try:
    # Connect to Jira
    jira = JIRA(
        server=JIRA_URL,
        basic_auth=(EMAIL, API_TOKEN)
    )

    print("✅ Connected to Jira Successfully!")

    # Read vulnerability report
    with open("findings.json", "r", encoding="utf-8") as f:
        vuln = json.load(f)

    # Create Jira Issue
    issue = jira.create_issue(
        project={"key": "SCRUM"},  # Change if your project key is different
        summary=f"Critical Vulnerability: {vuln['type']}",
        description=f"""
Severity: {vuln['severity']}
Type: {vuln['type']}
File: {vuln['file']}
Line: {vuln['line']}

Description:
{vuln['description']}

Recommendation:
{vuln['recommendation']}
""",
        issuetype={"name": "Task"}
    )

    print(f"✅ Created Jira Ticket: {issue.key}")
    print(f"🔗 {JIRA_URL}/browse/{issue.key}")

except Exception as e:
    print(f"❌ Error: {e}")