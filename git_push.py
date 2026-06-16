import subprocess

subprocess.run([
    "git",
    "push",
    "-u",
    "origin",
    "fix-SCRUM-8"
])

print("Branch Pushed")