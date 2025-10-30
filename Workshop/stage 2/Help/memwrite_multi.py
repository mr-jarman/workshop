#!/usr/bin/env python3
# memwrite_multi.py
# Usage:
#  sudo ./memwrite_multi.py <PID> <address|file> <new_value> [--bits 32]
# If <address|file> is a filename that exists, it will write to every address listed in that file (one per line).
# Example: sudo ./memwrite_multi.py 12345 0x55aabbcc 2000000000 --bits 64
# Example: sudo ./memwrite_multi.py 12345 matches.txt 2000000000 --bits 64

import sys, struct, os, argparse

def write_mem(pid, addr, val, bits):
    fmt = '<I' if bits==32 else '<Q'
    data = struct.pack(fmt, val)
    with open(f"/proc/{pid}/mem", "rb+", 0) as mem:
        mem.seek(addr)
        mem.write(data)

def addresses_from_file(path):
    addrs = []
    with open(path, "r") as f:
        for line in f:
            line = line.strip()
            if not line: continue
            try:
                addrs.append(int(line, 16))
            except ValueError:
                pass
    return addrs

def main():
    p = argparse.ArgumentParser()
    p.add_argument("pid", type=int)
    p.add_argument("target")
    p.add_argument("value", type=int)
    p.add_argument("--bits", type=int, choices=(32,64), default=32)
    args = p.parse_args()

    if os.path.isfile(args.target):
        addrs = addresses_from_file(args.target)
    else:
        # parse as single hex address
        try:
            addrs = [int(args.target, 16)]
        except ValueError:
            print("Target is not a file and not a hex address.")
            sys.exit(2)

    print(f"[+] Writing {args.value} ({args.bits}-bit) to {len(addrs)} addresses in PID {args.pid} ...")
    for a in addrs:
        try:
            write_mem(args.pid, a, args.value, args.bits)
            print(f"[+] Wrote 0x{args.value:x} to 0x{a:016x}")
        except Exception as e:
            print(f"[-] Failed 0x{a:016x}: {e}")

if __name__ == "__main__":
    main()
