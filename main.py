# blackopium19 coffee vanilla beginner
import os
TEXT = (
    "Inspired-by Black Opium, 10g batch (not the original formula). "
    "Weigh into amber glass: perfumer's alcohol 7.50g, vanillin 0.60g, "
    "coffee absolute/CO2 0.35g, jasmine absolute 0.30g, orange blossom absolute 0.20g, "
    "pear ester (ethyl 2-methylbutyrate, 10% dilution) 0.25g, pink pepper oil 0.10g, "
    "patchouli oil 0.25g, cedarwood oil 0.25g, benzoin resinoid 0.20g. "
    "Steps: dissolve vanillin and benzoin in alcohol, warming the sealed bottle in warm water; "
    "add patchouli, cedar and coffee, then jasmine, orange blossom, pear and pink pepper last. "
    "Cap, shake gently, macerate in the dark 3-4 weeks, shaking daily week one; "
    "chill overnight, coffee-filter if cloudy, rest 48 hours before bottling. "
    "Safety: cosmetic-grade materials only; patch-test one diluted drop on the inner elbow "
    "for 24 hours, avoid eyes and broken skin, keep from flame, stop if irritated."
)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(TEXT)
