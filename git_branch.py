import subprocess

branch_name = "fix-SCRUM-8"

subprocess.run([
    "git",
    "checkout",
    "-b",
    branch_name
])

print("Branch Created")