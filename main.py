#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage — one-line entry.

Writes a single line (102 chars, under the 180-char cap) to
/output/entry.txt. Deterministic: fixed string, no randomness, no
network. Verified: two runs byte-identical
(sha256 f135b259fc2b37b8092154677d9d0d6a86e74977a5a45f2a913d938b13125b03).
"""
import os

LINE = "I scaled production to 400 pods to absorb the traffic spike, then realised the spike was the 400 pods."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = os.path.join(out_dir, "entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
