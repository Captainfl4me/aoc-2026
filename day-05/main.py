#!/usr/bin/env python3
"""Advent of Code 2026 — daily solution scaffold.

Usage:
    python3 main.py            # runs on the real input
    python3 main.py --test     # runs on test.txt
    python3 main.py <path>     # runs on a custom file
"""

import sys
from pathlib import Path
from collections import deque

ROOT = Path(__file__).resolve().parents[1]
DAY = Path(__file__).resolve().parent.name  # e.g. day-01


def read_input(path: Path) -> str:
    return path.read_text().strip()


def parse(data: str):
    return data.splitlines()

def apply_cmd(current, cmd):
    if cmd == "[oct]":
        return f"{oct(int(current))}"[2:]
    elif cmd == "[bksp]":
        if len(current) == 1:
            return "0"
        else:
            return current[:-1]
    elif cmd[1] == '*':
        return str(int(current)*int(cmd[2]))
    elif cmd[1] == '/':
        return str(int(int(current)/int(cmd[2])))
    elif cmd[2:4] == "->":
        return current.replace(cmd[1], cmd[4])
    else:
        if current == "0":
            return cmd[1]
        else:
            return current + cmd[1]

def part1(data) -> int:
    data = data[0]
    instruc = data.split(' ')

    hs = set([])
    nodes = deque([(1, apply_cmd("0", i)) for i in instruc])
    while nodes:
        n, disp = nodes.pop()

        if n <= 2:
            for i in instruc:
                nodes.append((n+1, apply_cmd(disp, i)))

        hs.add(int(disp))

    return sum(hs)


def part2(data) -> int:
    data = data[0]
    instruc = data.split(' ')

    hs = set([])
    nodes = deque([(1, apply_cmd("0", i)) for i in instruc])
    while nodes:
        n, disp = nodes.pop()
        hs.add(int(disp))

        for i in instruc:
            if disp == "0":
                if i != "[oct]" and i != "[bksp]" and i[1] != '*' and i[1] != '/' and i[2:4] != "->":
                    new_disp = apply_cmd(disp, i)
                    if len(new_disp) <= 4 and int(new_disp) not in hs:
                        nodes.append((n+1, apply_cmd(disp, i)))
            else:
                new_disp = apply_cmd(disp, i)
                if len(new_disp) <= 4 and int(new_disp) not in hs:
                    nodes.append((n+1, apply_cmd(disp, i)))

    return sum(hs)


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
