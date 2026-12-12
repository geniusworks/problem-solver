import re
import sys
from typing import List, Tuple, Optional

def parse_instruction(line: str) -> Tuple[str, int, Optional[Tuple[str, int]]]:
    line = line.strip()
    if not line:
        raise ValueError("Empty instruction line")

    condition = None
    condition_match = re.search(r'\s+if\s+acc\s+([<>])\s+(-?\d+)\s*$', line)
    if condition_match:
        comparator = condition_match.group(1)
        cond_val = int(condition_match.group(2))
        condition = (comparator, cond_val)
        line = line[:condition_match.start()].strip()


    add_match = re.match(r'^acc\s*=\s*acc\s*\+\s*(-?\d+)\s*$', line)
    if add_match:
        x = int(add_match.group(1))
        return ('add', x, condition)

    sub_match = re.match(r'^acc\s*=\s*(-?\d+)\s*-\s*acc\s*$', line)
    if sub_match:
        x = int(sub_match.group(1))
        return ('sub', x, condition)

    raise ValueError(f"Failed to parse instruction: {line}")

def execute_instruction(acc: int, op: str, value: int, condition: Optional[Tuple[str, int]]) -> int:
    if condition is not None:
        comparator, cond_val = condition
        if comparator == '<':
            if not (acc < cond_val):
                return acc
        elif comparator == '>':
            if not (acc > cond_val):
                return acc
        else:
            raise ValueError(f"Unknown comparator: {comparator}")

    if op == 'add':
        return acc + value
    elif op == 'sub':
        return value - acc
    else:
        raise ValueError(f"Unknown op: {op}")

def solve() -> int:
    try:
        with open('input.txt', 'r') as f:
            lines = f.readlines()
    except FileNotFoundError:
        raise

    acc = 2026

    for line in lines:
        line = line.strip()
        if not line:
            continue

        op, value, condition = parse_instruction(line)
        acc = execute_instruction(acc, op, value, condition)

    return acc

if __name__ == '__main__':
    print(solve())
