import re
from typing import Set, Tuple


def apply_button(value: int, button: str) -> int:
    if button == "oct":
        if value == 0:
            return 0
        oct_str = oct(value)[2:]
        return int(oct_str)

    if button == "bksp":
        s = str(value)
        if len(s) <= 1:
            return 0
        new_s = s[:-1]
        return int(new_s)

    if button.startswith('*'):
        try:
            multiplier = int(button[1:])
            return value * multiplier
        except ValueError:
            return value

    if button.startswith('/'):
        try:
            divisor = int(button[1:])
            if divisor == 0:
                return value
            return value // divisor
        except ValueError:
            return value

    if '->' in button:
        try:
            parts = button.split('->')
            old_digit = parts[0]
            new_digit = parts[1]
            s = str(value)
            new_s = s.replace(old_digit, new_digit)
            return int(new_s)
        except (ValueError, IndexError):
            return value

    try:
        digit = int(button)
        if value == 0:
            return digit
        return value * 10 + digit
    except ValueError:
        return value


def parse_buttons(line: str) -> list:
    buttons = re.findall(r'\[([^\]]+)\]', line)
    return buttons


def solve() -> int:
    try:
        with open('input.txt', 'r') as f:
            content = f.read().strip()
    except FileNotFoundError:
        return 0

    if not content:
        return 0

    buttons = parse_buttons(content)

    if not buttons:
        return 0


    all_reachable = set()

    current = {0}
    all_reachable.update(current)

    next_level = set()
    for val in current:
        for btn in buttons:
            new_val = apply_button(val, btn)
            next_level.add(new_val)
    all_reachable.update(next_level)

    current = next_level
    next_level = set()
    for val in current:
        for btn in buttons:
            new_val = apply_button(val, btn)
            next_level.add(new_val)
    all_reachable.update(next_level)

    current = next_level
    next_level = set()
    for val in current:
        for btn in buttons:
            new_val = apply_button(val, btn)
            next_level.add(new_val)
    all_reachable.update(next_level)

    return sum(all_reachable)


if __name__ == '__main__':
    print(solve())
