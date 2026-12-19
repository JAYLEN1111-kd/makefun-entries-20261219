# outage19 database nap alert
import os
TEXT = (
    "Production ghosted us "
    "(Friday deploy, author vanished, "
    "rollback button also missing)."
)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(TEXT)
