import json

vulnerability = {
    "severity": "Critical",
    "type": "SQL Injection",
    "file": "app.py",
    "line": 45,
    "description": "Unsanitized user input is used in SQL query",
    "recommendation": "Use parameterized queries"
}

with open("findings.json", "w") as f:
    json.dump(vulnerability, f, indent=4)

print("Vulnerability saved to findings.json")