#!/usr/bin/env python3
"""Advent of Code 2026 — daily solution scaffold.

Usage:
    python3 main.py            # runs on the real input
    python3 main.py --test     # runs on test.txt
    python3 main.py <path>     # runs on a custom file
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DAY = Path(__file__).resolve().parent.name  # e.g. day-01


def read_input(path: Path) -> str:
    return path.read_text().strip()

def parse(data: str):
    return data.splitlines()

def part1(data) -> int:
    res_sum = 0
    for barcode in data:
        min_size = 0
        for res_size in range(1, len(barcode)+1):
            pool = ['?' for _ in range(res_size)]

            cursor = 0
            match = True
            for c in barcode:
                if c != '?':
                    if pool[cursor] == '?':
                        pool[cursor] = c
                    elif pool[cursor] != c:
                        match = False
                        break

                if cursor >= (res_size - 1):
                    cursor = 0
                else:
                    cursor += 1
            
            if match == True:
                min_size = res_size
                break

        res_sum += min_size
    return res_sum


def part2(data) -> int:
    res_sum = 0
    barcode = ''.join(data)

    min_size = 0
    for res_size in range(1, len(barcode)+1):
        pool = ['?' for _ in range(res_size)]

        cursor = 0
        match = True
        for c in barcode:
            if c != '?':
                if pool[cursor] == '?':
                    pool[cursor] = c
                elif pool[cursor] != c:
                    match = False
                    break

            if cursor >= (res_size - 1):
                cursor = 0
            else:
                cursor += 1
        
        if match == True:
            min_size = res_size
            break

    return min_size


def main() -> None:
    args = sys.argv[1:]
    if args and not args[0].startswith("-"):
        path = Path(args[0])
    else:
        filename = "test.txt" if "--test" in args else "input.txt"
        path = ROOT / "aoc-2026-inputs" / DAY / filename
    data = parse(read_input(path))
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
