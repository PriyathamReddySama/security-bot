import subprocess

branch_name = "fix-SCRUM-8"

subprocess.run(
    ["git", "checkout", "-b", branch_name],
    check=True
)

print(f"Created branch: {branch_name}")