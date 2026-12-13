import sys


def solve() -> int:
    try:
        with open('input.txt', 'r') as f:
            lines = f.readlines()
    except FileNotFoundError:
        return 0

    grid = [line.strip() for line in lines if line.strip()]

    if not grid:
        return 0

    R = len(grid)
    C = len(grid[0])

    count = 0

    for r in range(R - 1):
        for c in range(C - 1):
            if grid[r][c] != '#':
                continue

            max_k = min(R - 1 - r, C - 1 - c)

            for k in range(1, max_k + 1):
                if grid[r][c + k] != '#':
                    continue
                if grid[r + k][c] != '#':
                    continue
                if grid[r + k][c + k] != '#':
                    continue

                count += 1

    return count


if __name__ == '__main__':
    print(solve())
