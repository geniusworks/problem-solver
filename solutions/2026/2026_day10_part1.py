import sys
from collections import deque

def solve() -> int:
    try:
        with open('input.txt', 'r') as f:
            content = f.read()
    except FileNotFoundError:
        content = sys.stdin.read()

    regions = []
    current_region = []
    for line in content.splitlines():
        if line.strip() == '':
            if current_region:
                regions.append(current_region)
                current_region = []
        else:
            current_region.append(line)
    if current_region:
        regions.append(current_region)

    total_product = 1
    for region in regions:
        min_instructions = solve_region(region)
        total_product *= min_instructions

    return total_product

def solve_region(grid):
    robots = []
    shelters = []
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '@':
                robots.append((r, c))
            elif grid[r][c] == 'S':
                shelters.append((r, c))

    num_robots = len(robots)
    num_shelters = len(shelters)

    if num_robots == 0:
        return 0

    def bfs(start):
        sr, sc = start
        dist = [[-1] * cols for _ in range(rows)]
        q = deque()
        q.append((sr, sc))
        dist[sr][sc] = 0

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        while q:
            r, c = q.popleft()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    if grid[nr][nc] != '#' and dist[nr][nc] == -1:
                        dist[nr][nc] = dist[r][c] + 1
                        q.append((nr, nc))
        return dist

    cost = [[0] * num_shelters for _ in range(num_robots)]

    for i, r_pos in enumerate(robots):
        dist_grid = bfs(r_pos)
        for j, s_pos in enumerate(shelters):
            sr, sc = s_pos
            d = dist_grid[sr][sc]
            cost[i][j] = d if d != -1 else float('inf')

    n = num_shelters
    full_mask = (1 << n) - 1
    dp = [float('inf')] * (1 << n)
    dp[0] = 0

    for mask in range(1 << n):
        i = bin(mask).count('1')
        if i >= num_robots:
            continue

        for j in range(n):
            if not (mask & (1 << j)):
                new_mask = mask | (1 << j)
                new_cost = dp[mask] + cost[i][j]
                if new_cost < dp[new_mask]:
                    dp[new_mask] = new_cost

    return int(dp[full_mask])

if __name__ == '__main__':
    print(solve())
