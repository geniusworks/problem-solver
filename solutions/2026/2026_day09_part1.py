import sys

def solve() -> int:
    try:
        with open('input.txt', 'r') as f:
            lines = f.read().splitlines()
    except FileNotFoundError:
        print("input.txt not found")
        return 0

    if not lines:
        return 0

    grid_lines = [line.strip() for line in lines if line.strip()]

    if not grid_lines:
        return 0

    rows = len(grid_lines)
    cols = len(grid_lines[0])

    grid = [list(line) for line in grid_lines]

    BASE_TIMES = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13
    }

    CONNECTIONS = {
        '|': {'U', 'D'},
        '-': {'L', 'R'},
        'F': {'D', 'R'},
        '7': {'D', 'L'},
        'L': {'U', 'R'},
        'J': {'U', 'L'}
    }

    DIRS = {
        'U': (-1, 0),
        'D': (1, 0),
        'L': (0, -1),
        'R': (0, 1)
    }

    OPPOSITES = {
        'U': 'D',
        'D': 'U',
        'L': 'R',
        'R': 'L'
    }

    def is_valid_shape(r, c, shape):
        shape_conns = CONNECTIONS[shape]

        for dir_name in ['U', 'D', 'L', 'R']:
            dr, dc = DIRS[dir_name]
            nr, nc = r + dr, c + dc

            if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
                if dir_name in shape_conns:
                    return False
                else:
                    continue

            neighbor_val = grid[nr][nc]

            if neighbor_val == '#':
                if dir_name in shape_conns:
                    return False
                else:
                    continue

            if neighbor_val == '.':
                continue

            neighbor_conns = CONNECTIONS[neighbor_val]
            opposite_dir = OPPOSITES[dir_name]

            if dir_name in shape_conns:
                if opposite_dir not in neighbor_conns:
                    return False
            else:
                if opposite_dir in neighbor_conns:
                    return False

        return True

    changed = True
    possible_shapes = ['|', '-', 'F', '7', 'L', 'J']

    while changed:
        changed = False
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '.':
                    valid_shapes = []
                    for shape in possible_shapes:
                        if is_valid_shape(r, c, shape):
                            valid_shapes.append(shape)

                    if len(valid_shapes) == 1:
                        grid[r][c] = valid_shapes[0]
                        changed = True

    total_time = 0
    for r in range(rows):
        for c in range(cols):
            cell = grid[r][c]
            if cell in BASE_TIMES:
                pos_factor = 1 + r + 1000 * c
                total_time += BASE_TIMES[cell] * pos_factor

    return total_time

if __name__ == '__main__':
    print(solve())
