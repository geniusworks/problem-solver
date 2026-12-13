import re
from collections import deque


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
        return int(s[:-1])

    if button.startswith('*'):
        multiplier = int(button[1:])
        return value * multiplier

    if button.startswith('/'):
        divisor = int(button[1:])
        if divisor == 0:
            return value
        return value // divisor

    if '->' in button:
        parts = button.split('->')
        old_digit = parts[0]
        new_digit = parts[1]
        s = str(value)
        new_s = s.replace(old_digit, new_digit)
        return int(new_s)

    digit = int(button)
    if value == 0:
        return digit
    return value * 10 + digit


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

    MAX_VAL = 9999

    visited = set()
    queue = deque()

    visited.add(0)
    queue.append(0)

    while queue:
        current_val = queue.popleft()

        for btn in buttons:
            next_val = apply_button(current_val, btn)

            if next_val > MAX_VAL:
                continue

            if next_val not in visited:
                visited.add(next_val)
                queue.append(next_val)

    return sum(visited)


if __name__ == '__main__':
    print(solve())
