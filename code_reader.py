from jira import JIRA
import re
import os

JIRA_URL = "https://reddy12sunny.atlassian.net"
EMAIL = "reddy12sunny@gmail.com"
API_TOKEN = os.getenv("JIRA_API_TOKEN")

jira = JIRA(
    server=JIRA_URL,
    basic_auth=(EMAIL, API_TOKEN)
)

issue = jira.search_issues(
    'project = SCRUM ORDER BY created DESC',
    maxResults=1
)[0]

description = issue.fields.description

print("Reading Jira Ticket...")
print()

file_match = re.search(r"File:\s*(.*)", description)

if file_match:
    file_path = file_match.group(1).strip()

    print("File Found:", file_path)

    with open(file_path, "r", encoding="utf-8") as f:
        code = f.read()

    print()
    print("Source Code:")
    print(code)