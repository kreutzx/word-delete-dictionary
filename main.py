"""Entry for make.fun "The Word You'd Delete From the Dictionary".

One word to erase from the dictionary forever: the world's most
dishonest word -- "I'm fine" never means fine, and it is also a
penalty. Delete it and nobody can ever pretend to be fine again.
Writes the single word to /output/entry.txt.
"""

import os

WORD = "Fine"  # 4 characters, within the 77-character gate.

with open(os.path.join("/output", "entry.txt"), "w", encoding="utf-8") as f:
    f.write(WORD)
