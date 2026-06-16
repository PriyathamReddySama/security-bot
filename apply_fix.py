import shutil

shutil.copy("app.py", "app.py.bak")
shutil.copy("fixed_app.py", "app.py")

print("Backup Created")
print("Fix Applied")