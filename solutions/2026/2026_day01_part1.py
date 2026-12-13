from collections import Counter


def solve() -> int:
    with open('input.txt', 'r') as f:
        lines = f.readlines()

    ids = []
    for line in lines:
        stripped = line.strip()
        if stripped:
            try:
                ids.append(int(stripped))
            except ValueError:
                pass

    if len(ids) < 3:
        raise ValueError("Need at least 3 IDs in the input")

    counter = Counter(ids)

    most_common_three = counter.most_common(3)

    top_ids = [item[0] for item in most_common_three]

    result = top_ids[0] * top_ids[1] * top_ids[2]

    return result


if __name__ == '__main__':
    print(solve())
