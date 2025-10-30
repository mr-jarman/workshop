#!/usr/bin/env python3
# memcompare.py
# Usage: ./memcompare.py a.txt b.txt c.txt > intersection.txt
# Each input file: one hex address per line (0x...).

import sys

def load_file(path):
    s = set()
    with open(path, "r") as f:
        for line in f:
            line = line.strip()
            if not line: continue
            try:
                addr = int(line, 16)
                s.add(addr)
            except ValueError:
                pass
    return s

if len(sys.argv) < 3:
    print("Usage: ./memcompare.py file1 file2 [file3 ...]")
    sys.exit(2)

sets = [load_file(p) for p in sys.argv[1:]]
common = sets[0]
for s in sets[1:]:
    common = common.intersection(s)

for a in sorted(common):
    print(f"0x{a:016x}")
