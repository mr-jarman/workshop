#!/usr/bin/env python3
# memsearch_save.py
# Usage: sudo ./memsearch_save.py <PID> <value> <out_file> [--bits 32]
# Example: sudo ./memsearch_save.py 12345 100 matches1.txt --bits 32

import sys, struct, argparse

def parse_maps(pid):
    regions = []
    with open(f"/proc/{pid}/maps", "r") as f:
        for line in f:
            parts = line.split()
            addr, perms = parts[0], parts[1]
            # include readable & writable regions (heap, anon, data)
            if 'r' in perms and ('w' in perms or 'p' in perms):
                a,b = addr.split('-')
                regions.append((int(a,16), int(b,16)))
    return regions

def search_pid(pid, value, bits):
    fmt = '<I' if bits==32 else '<Q'
    target = struct.pack(fmt, value)
    regions = parse_maps(pid)
    hits = []
    with open(f"/proc/{pid}/mem", "rb", 0) as mem:
        for (start, end) in regions:
            size = end - start
            try:
                mem.seek(start)
                chunk = mem.read(size)
            except (PermissionError, OSError):
                continue
            if not chunk:
                continue
            i = chunk.find(target)
            while i != -1:
                addr = start + i
                hits.append(addr)
                i = chunk.find(target, i+1)
    return hits

def main():
    p = argparse.ArgumentParser(description="Search process memory and save matches to file")
    p.add_argument("pid", type=int)
    p.add_argument("value", type=int)
    p.add_argument("out", type=str)
    p.add_argument("--bits", type=int, choices=(32,64), default=32)
    args = p.parse_args()

    print(f"[+] Searching PID {args.pid} for {args.value} ({args.bits}-bit)...")
    addrs = search_pid(args.pid, args.value, args.bits)
    print(f"[+] Found {len(addrs)} matches. Writing to {args.out}")
    with open(args.out, "w") as f:
        for a in addrs:
            f.write(f"0x{a:016x}\n")
    print("[+] Done.")

if __name__ == "__main__":
    main()
