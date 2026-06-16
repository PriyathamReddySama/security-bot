from jira import JIRA
import re
import os

JIRA_URL = "https://reddy12sunny.atlassian.net"
EMAIL = "reddy12sunny@gmail.com"
API_TOKEN = os.getenv("JIRA_API_TOKEN")

# Connect to Jira
jira = JIRA(
    server=JIRA_URL,
    basic_auth=(EMAIL, API_TOKEN)
)

# Get latest ticket
issue = jira.search_issues(
    'project = SCRUM ORDER BY created DESC',
    maxResults=1
)[0]

description = issue.fields.description

# Extract file name
file_match = re.search(r"File:\s*(.*)", description)

if not file_match:
    print("No file found in ticket")
    exit()

file_path = file_match.group(1).strip()

# Read vulnerable code
with open(file_path, "r", encoding="utf-8") as f:
    code = f.read()

print("Original Code:")
print(code)

# Simulated AI Fix
fixed_code = """
user_input = input("Enter username: ")

query = "SELECT * FROM users WHERE username=%s"

params = (user_input,)

print(query)
print(params)
"""

# Save fixed version
with open("fixed_" + file_path, "w", encoding="utf-8") as f:
    f.write(fixed_code)

print("\\nFixed code saved to:", "fixed_" + file_path)