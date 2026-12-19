# pillow19 innocent soft defendant
import os
TEXT = (
    "Your Honor, I held nobody hostage; he renewed our five-minute "
    "contract eleven times and blamed the furniture."
)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(TEXT)
