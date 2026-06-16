import subprocess

subprocess.run(["git", "add", "."])

subprocess.run([
    "git",
    "commit",
    "-m",
    "Fix SCRUM-8 SQL Injection"
])

print("Commit Created")