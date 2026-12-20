#!/usr/bin/env python3
# The houseplant that stopped believing promises to move it closer to light.
import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("the third time you said you'd move me closer to light i learned not to lean anymore\n")
