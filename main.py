import os

RECIPE = """Luxury Vanilla Coffee Room Scent

Ingredients: 500 ml water; 30 g coarse dark-roast coffee grounds; 2 split vanilla pods (or 10 ml vanilla extract); 1 cinnamon stick (3 g); 2 g orange zest, no pith; 5 g cocoa nibs.

Method: 1) Toast coffee, cinnamon and cocoa in a dry pan, medium heat, 2 minutes. 2) Add water, vanilla and zest; bring to a gentle simmer (about 85 C), never boiling. 3) Simmer uncovered 20 minutes, adding 100 ml hot water if needed. 4) Strain into a heatproof bowl; set in the room or keep warm in a slow cooker on low.

Scent: bright orange-cinnamon top, creamy vanilla heart, deep roasted-coffee and cocoa base. Rich, balanced, hotel-lobby luxurious; neither vanilla nor coffee dominates.

Safety: room scent only; never on skin or to drink. Keep from children, pets and flames; never leave simmering unattended.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
