import sys


def solve() -> int:
    try:
        with open('input.txt', 'r') as f:
            lines = f.readlines()
    except FileNotFoundError:
        return 0

    grid = [line.rstrip('\n').rstrip('\r') for line in lines]
    while grid and grid[-1] == '':
        grid.pop()

    if not grid:
        return 0

    R = len(grid)
    C = len(grid[0]) if R > 0 else 0

    trees = set()
    for r in range(R):
        for c in range(C):
            if grid[r][c] == '#':
                trees.add((r, c))

    tree_list = list(trees)
    N = len(tree_list)

    if N < 4:
        return 0

    count = 0

    for i in range(N):
        r1, c1 = tree_list[i]
        for j in range(N):
            if i == j:
                continue
            r2, c2 = tree_list[j]

            dr = r2 - r1
            dc = c2 - c1

            d_r1 = r1 - dc
            d_c1 = c1 + dr
            c_r1 = r2 - dc
            c_c1 = c2 + dr

            if (0 <= d_r1 < R and 0 <= d_c1 < C and
                0 <= c_r1 < R and 0 <= c_c1 < C and
                (d_r1, d_c1) in trees and (c_r1, c_c1) in trees):
                count += 1

            d_r2 = r1 + dc
            d_c2 = c1 - dr
            c_r2 = r2 + dc
            c_c2 = c2 - dr

            if (0 <= d_r2 < R and 0 <= d_c2 < C and
                0 <= c_r2 < R and 0 <= c_c2 < C and
                (d_r2, d_c2) in trees and (c_r2, c_c2) in trees):
                count += 1

    return count // 8


if __name__ == '__main__':
    print(solve())
