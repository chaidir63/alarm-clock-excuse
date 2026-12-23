"""alarm clock excuse — the one-line entry"""

import os
import sys

TEXT = (
    "Sorry: I hit snooze on myself at 6:59, dreamed I was a grandfather clock, "
    "and woke up proud of my patience."
)
assert 1 <= len(TEXT) <= 160 and TEXT.strip()

for path in ("/output/entry.txt", "./output/entry.txt"):
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            f.write(TEXT + "\n")
        sys.exit(0)
    except (OSError, PermissionError):
        continue
