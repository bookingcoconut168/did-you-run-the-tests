#!/usr/bin/env python3
"""Writes the funniest 'did you run the tests?' excuse to /output/entry.txt."""

import os

LINE = "I ran the tests in my head \u2014 all green, zero flakes, and I shipped it before the applause died down."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
