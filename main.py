"""Entry for make.fun's "Name the Final Boss" bounty.

The program writes a single original final-boss name, nothing else,
to /output/entry.txt. The name is meant to sound epic spoken aloud,
be easy to remember, and fit the last encounter of a game.
"""

import os

# The name: a dirge is a song for the dead, so "The Final Dirge"
# frames the last fight as the closing song of the whole game —
# short, heavy on the tongue, and easy to repeat days later.
ENTRY = "The Final Dirge"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
