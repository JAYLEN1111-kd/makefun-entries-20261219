# latework19 elevator audit socks
import os
TEXT = (
    "My elevator parked between floors and forced me to binge "
    "the building's fire-alarm test like a podcast with no skip button."
)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(TEXT)
