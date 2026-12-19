# grandma19 cloud plumber explanation
import os
TEXT = (
    "Grandma, I'm a cloud plumber: I unclog companies' invisible filing "
    "cabinets before their secrets flood the whole office."
)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(TEXT)
