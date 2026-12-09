"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

One sentence proving the writer is a real human, not an AI.
"""

ENTRY = "I burned toast at 2am, apologized to the toaster out loud, and my mom still brings it up every Tết."

# Gate: exactly one sentence, 1-250 characters, at most 25 words.
assert 1 <= len(ENTRY) <= 250, f"entry must be 1-250 chars, got {len(ENTRY)}"
words = ENTRY.split()
assert len(words) <= 25, f"entry must be at most 25 words, got {len(words)}"
assert ENTRY.strip(), "entry must not be blank"

import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
