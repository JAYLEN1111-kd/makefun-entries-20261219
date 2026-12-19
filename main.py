# groupchat19 screenshot peace treaty
import os
TEXT = (
    "Pause: screenshots exist, grandma just joined this chat, "
    "and the loser still owes everyone bubble tea."
)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(TEXT)
