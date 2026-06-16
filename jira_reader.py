from jira import JIRA
import os

print("1. Script started")

JIRA_URL = "https://reddy12sunny.atlassian.net"
EMAIL = "reddy12sunny@gmail.com"

API_TOKEN = os.getenv("JIRA_API_TOKEN")

print("2. Attempting Jira connection")

jira = JIRA(
    server=JIRA_URL,
    basic_auth=(EMAIL, API_TOKEN)
)

print("3. Connected successfully")

issues = jira.search_issues(
    'project = SCRUM ORDER BY created DESC'
)

print(f"4. Found {len(issues)} issues")

for issue in issues:
    print("Ticket:", issue.key)
    print("Summary:", issue.fields.summary)
    print("Status:", issue.fields.status.name)
    print("-" * 50)

print("5. Script finished")