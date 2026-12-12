import re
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

def merge_intervals(intervals: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
    if not intervals:
        return []
    intervals = [(l, h) for l, h in intervals if l <= h]
    if not intervals:
        return []

    intervals.sort(key=lambda x: x[0])
    merged = [list(intervals[0])]
    for low, high in intervals[1:]:
        if low <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], high)
        else:
            merged.append([low, high])
    return [tuple(x) for x in merged]

def shift_intervals(intervals: List[Tuple[int, int]], shift: int) -> List[Tuple[int, int]]:
    return [(l + shift, h + shift) for l, h in intervals]

def reflect_intervals(intervals: List[Tuple[int, int]], X: int) -> List[Tuple[int, int]]:
    return [(X - h, X - l) for l, h in intervals]

def intersect_with_less_than(intervals: List[Tuple[int, int]], upper_bound: int) -> List[Tuple[int, int]]:
    result = []
    for l, h in intervals:
        if l > upper_bound:
            continue
        new_h = min(h, upper_bound)
        if l <= new_h:
            result.append((l, new_h))
    return result

def intersect_with_greater_than(intervals: List[Tuple[int, int]], lower_bound: int) -> List[Tuple[int, int]]:
    result = []
    for l, h in intervals:
        if h < lower_bound:
            continue
        new_l = max(l, lower_bound)
        if new_l <= h:
            result.append((new_l, h))
    return result

def solve() -> int:
    try:
        with open('input.txt', 'r') as f:
            lines = [l.strip() for l in f if l.strip()]
    except FileNotFoundError:
        raise

    instructions = [parse_instruction(line) for line in lines]

    current_set = [(2026, 2026)]

    for op, X, condition in reversed(instructions):
        if condition is None:
            if op == 'add':
                current_set = shift_intervals(current_set, -X)
            else:
                current_set = reflect_intervals(current_set, X)
        else:
            comp, cond_val = condition

            if op == 'add':
                active_inputs = shift_intervals(current_set, -X)
            else:
                active_inputs = reflect_intervals(current_set, X)

            passive_inputs = current_set

            if comp == '<':
                active_filtered = intersect_with_less_than(active_inputs, cond_val - 1)

                passive_filtered = intersect_with_greater_than(passive_inputs, cond_val)

            elif comp == '>':
                active_filtered = intersect_with_greater_than(active_inputs, cond_val + 1)

                passive_filtered = intersect_with_less_than(passive_inputs, cond_val)

            new_set = active_filtered + passive_filtered
            current_set = merge_intervals(new_set)

    count = 0
    for l, h in current_set:
        count += (h - l + 1)

    return count

if __name__ == '__main__':
    print(solve())
