from collections import defaultdict, deque
import math


def solve():
    try:
        with open('input.txt', 'r') as f:
            lines = f.readlines()
    except FileNotFoundError:
        raise FileNotFoundError("input.txt not found")

    adjacency = defaultdict(set)
    nodes = set()

    for line in lines:
        line = line.strip()
        if not line:
            continue
        parts = line.split('-', 1)
        if len(parts) != 2:
            continue
        id_str = parts[0].strip()
        neighbors_str = parts[1].strip()

        try:
            current_node = int(id_str)
        except ValueError:
            continue

        nodes.add(current_node)

        if neighbors_str:
            neighbor_ids_str = neighbors_str.split(',')
            for n_str in neighbor_ids_str:
                n_str = n_str.strip()
                if not n_str:
                    continue
                try:
                    neighbor_id = int(n_str)
                except ValueError:
                    continue
                nodes.add(neighbor_id)
                adjacency[current_node].add(neighbor_id)
                adjacency[neighbor_id].add(current_node)

    V = len(nodes)
    if V == 0:
        raise ValueError("No nodes found in input")

    N = int(math.isqrt(V))
    if N * N != V:
        raise ValueError(f"Node count {V} is not a perfect square")

    corners = [node for node in nodes if len(adjacency[node]) == 2]

    if len(corners) != 4:
        raise ValueError(f"Expected 4 corners, found {len(corners)}")

    def bfs_distances(start):
        dist = {start: 0}
        q = deque([start])
        while q:
            u = q.popleft()
            for v in adjacency[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    q.append(v)
        return dist

    A = corners[0]
    dist_from_A = bfs_distances(A)

    valid_Bs = [c for c in corners if c != A and dist_from_A.get(c, -1) == N - 1]
    if not valid_Bs:
        raise ValueError("Could not find adjacent corner B")
    B = valid_Bs[0]

    dist_from_B = bfs_distances(B)

    def get_grid_coords(node_id):
        d_A = dist_from_A[node_id]
        d_B = dist_from_B[node_id]

        num_r = d_A + d_B - N + 1
        num_c = d_A - d_B + N - 1

        if num_r % 2 != 0 or num_c % 2 != 0:
            raise ValueError(f"Non-integer grid coordinates for node {node_id}: r={num_r/2}, c={num_c/2}")

        r = num_r // 2
        c = num_c // 2
        return r, c

    r1, c1 = get_grid_coords(1)
    r2, c2 = get_grid_coords(2)
    r3, c3 = get_grid_coords(3)
    r_target, c_target = get_grid_coords(2026)

    P1 = (47, 30)
    P2 = (29, 59)
    P3 = (56, 35)


    dr21 = r2 - r1
    dc21 = c2 - c1
    dr31 = r3 - r1
    dc31 = c3 - c1

    dx21 = P2[0] - P1[0]
    dy21 = P2[1] - P1[1]
    dx31 = P3[0] - P1[0]
    dy31 = P3[1] - P1[1]

    det = dr21 * dc31 - dr31 * dc21

    if det == 0:
        raise ValueError("Degenerate grid coordinates, cannot determine orientation")

    vx_r = (dx21 * dc31 - dx31 * dc21) / det
    vx_c = (dr21 * dx31 - dr31 * dx21) / det

    vy_r = (dy21 * dc31 - dy31 * dc21) / det
    vy_c = (dr21 * dy31 - dr31 * dy21) / det

    dr_target = r_target - r1
    dc_target = c_target - c1

    x_target = P1[0] + dr_target * vx_r + dc_target * vx_c
    y_target = P1[1] + dr_target * vy_r + dc_target * vy_c

    x_final = round(x_target)
    y_final = round(y_target)

    return f"{x_final},{y_final}"


if __name__ == '__main__':
    print(solve())
