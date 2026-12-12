from collections import Counter

def solve() -> int:
    with open('input.txt') as f:
        content = f.read()

    ids = []
    for line in content.strip().split('\n'):
        line = line.strip()
        if line:
            try:
                ids.append(int(line))
            except ValueError:
                pass

    if len(ids) < 3:
        raise ValueError("Need at least 3 IDs in the input")

    freq = Counter(ids)

    sorted_ids = sorted(freq.items(), key=lambda x: (x[1], x[0]))

    three_least_common = [id for id, count in sorted_ids[:3]]

    result = 1
    for id in three_least_common:
        result *= id

    return result

if __name__ == '__main__':
    print(solve())
