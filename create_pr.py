from github import Github

TOKEN = ""

g = Github(TOKEN)

repo = g.get_repo(
    "PriyathamReddySama/security-bot"
)

pr = repo.create_pull(
    title="Fix SCRUM-8 SQL Injection",
    body="Automated vulnerability remediation",
    head="fix-SCRUM-8",
    base="master"
)

print(pr.html_url)