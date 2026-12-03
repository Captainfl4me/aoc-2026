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

REPEAT_PATTERN = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

def compute_path_between_waypoints(current, next) -> int:
    offset_of_current = REPEAT_PATTERN[current]
    if REPEAT_PATTERN[next] > offset_of_current:
        r_to_next = REPEAT_PATTERN[next]
    else:
        r_to_next = REPEAT_PATTERN[next] + 6
    return abs(r_to_next - offset_of_current) 

def part1(data) -> int:
    data = data[0] # first line
    current = 'r'
    dist = 0
    for waypoint in data:
        dist += compute_path_between_waypoints(current, waypoint)
        current = waypoint
    return dist


def part2(data) -> int:
    data = data[0] # first line
    instruction_dict = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}
    key_list = list(instruction_dict.keys())
    for w in data:
        instruction_dict[w] += 1
    
    current = 'r'
    dist = 0
    for i in range(len(data)):
        for k in range(6):
            instruction_to_select = key_list[(key_list.index(current) - k) % 6]
            if instruction_dict[instruction_to_select] > 0:
                instruction_dict[instruction_to_select] -= 1
                break

        dist += compute_path_between_waypoints(current, instruction_to_select)
        current = instruction_to_select
    return dist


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
