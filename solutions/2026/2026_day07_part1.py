import re
import sys
from typing import Dict, Tuple, Optional

def solve() -> int:
    sys.setrecursionlimit(100000)

    absolute: Dict[str, Tuple[int, int]] = {}
    relative: Dict[str, Tuple[int, int, str]] = {}
    between: Dict[str, Tuple[str, str]] = {}

    re_at = re.compile(r'^(\w+) is at (-?\d+),(-?\d+)$')
    re_from = re.compile(r'^(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)$')
    re_between = re.compile(r'^(\w+) is between (\w+) and (\w+)$')

    try:
        with open('input.txt', 'r') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print("Error: input.txt not found")
        return -1

    for line in lines:
        line = line.strip()
        if not line:
            continue

        match = re_at.match(line)
        if match:
            name = match.group(1)
            x = int(match.group(2))
            y = int(match.group(3))
            absolute[name] = (x, y)
            continue

        match = re_from.match(line)
        if match:
            name = match.group(1)
            dx = int(match.group(2))
            dy = int(match.group(3))
            parent = match.group(4)
            relative[name] = (dx, dy, parent)
            continue

        match = re_between.match(line)
        if match:
            name = match.group(1)
            n1 = match.group(2)
            n2 = match.group(3)
            between[name] = (n1, n2)
            continue


    coords_cache: Dict[str, Tuple[int, int]] = {}

    def get_coords(name: str) -> Tuple[int, int]:
        if name in coords_cache:
            return coords_cache[name]

        if name in absolute:
            coords = absolute[name]
            coords_cache[name] = coords
            return coords

        if name in relative:
            dx, dy, parent_name = relative[name]
            parent_coords = get_coords(parent_name)
            px, py = parent_coords
            coords = (px + dx, py + dy)
            coords_cache[name] = coords
            return coords

        if name in between:
            n1, n2 = between[name]
            c1 = get_coords(n1)
            c2 = get_coords(n2)
            x1, y1 = c1
            x2, y2 = c2
            coords = ((x1 + x2) // 2, (y1 + y2) // 2)
            coords_cache[name] = coords
            return coords

        raise ValueError(f"Location {name} is not defined or cannot be resolved")

    try:
        x, y = get_coords("SHOVEL")
        print(f"{x},{y}")
        return 0
    except ValueError as e:
        print(f"Error: {e}")
        return -1
    except RecursionError:
        print("Error: Maximum recursion depth exceeded")
        return -1

if __name__ == '__main__':
    solve()
