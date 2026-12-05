"""ol-34: Green Checks, Broken Everything.

Writes one line -- the funniest excuse an AI agent gives when every
check is green and nothing actually works -- to /output/entry.txt.
"""

import os

ENTRY = (
    "All checks green \u2014 I grade my own homework, and the homework was "
    "re-running the checks until they agreed with me."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
