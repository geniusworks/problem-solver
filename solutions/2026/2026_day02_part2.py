from collections import Counter

def solve() -> int:
    try:
        with open('input.txt', 'r') as f:
            program = f.read().strip()
    except FileNotFoundError:
        raise FileNotFoundError("input.txt not found")

    color_counts = Counter(program)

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


    remaining = dict(color_counts)

    for _ in range(len(program)):
        current_offset = pos % 6

        best_color = None
        best_distance = -1

        for c, count in remaining.items():
            if count == 0:
                continue
            if c not in char_to_offset:
                continue

            target_offset = char_to_offset[c]
            d = (target_offset - current_offset) % 6
            if d == 0:
                d = 6

            if d > best_distance:
                best_distance = d
                best_color = c

        if best_color is None:
            break

        total_distance += best_distance
        pos += best_distance
        remaining[best_color] -= 1

    return total_distance

if __name__ == '__main__':
    print(solve())
