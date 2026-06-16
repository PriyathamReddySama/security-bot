from jira import JIRA

JIRA_URL = "https://reddy12sunny.atlassian.net"
EMAIL = "reddy12sunny@gmail.com"
import os
API_TOKEN = os.getenv("JIRA_API_TOKEN")
jira = JIRA(
    server=JIRA_URL,
    basic_auth=(EMAIL, API_TOKEN)
)

issues = jira.search_issues(
    'project = SCRUM ORDER BY created DESC',
    maxResults=1
)

issue = issues[0]

print("Ticket:", issue.key)
print("Summary:", issue.fields.summary)
print("Description:")
print(issue.fields.description)