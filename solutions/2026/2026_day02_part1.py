def solve() -> int:
    try:
        with open('input.txt', 'r') as f:
            program = f.read().strip()
    except FileNotFoundError:
        raise FileNotFoundError("input.txt not found")

    char_to_offset = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    }

    pos = 0
    total_distance = 0

    for c in program:
        if c not in char_to_offset:
            continue

        target_offset = char_to_offset[c]
        current_offset = pos % 6

        d = (target_offset - current_offset) % 6
        if d == 0:
            d = 6

        total_distance += d
        pos += d

    return total_distance

if __name__ == '__main__':
    print(solve())
