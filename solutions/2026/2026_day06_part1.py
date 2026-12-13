from collections import defaultdict, deque
import math


def solve() -> int:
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
        pass

    if V == 1:
        return list(nodes)[0]

    corners = []
    for node in nodes:
        if len(adjacency[node]) == 2:
            corners.append(node)


    if len(corners) < 4:
        if len(corners) == 0:
            raise ValueError("Could not find 4 corners")
        if len(corners) > 4:
            corners = corners[:4]
        else:
            raise ValueError(f"Expected 4 corners, found {len(corners)}")

    target_dist = N - 1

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

    c1 = corners[0]
    dist_from_c1 = bfs_distances(c1)

    candidates = [node for node in nodes if dist_from_c1.get(node, -1) == target_dist]

    if not candidates:
        raise ValueError("No candidates found at target distance from first corner")

    center_id = None
    for candidate in candidates:
        is_center = True
        for c in corners[1:]:
            dist_to_c = bfs_distances(candidate)
            if dist_to_c.get(c, -1) != target_dist:
                is_center = False
                break
        if is_center:
            center_id = candidate
            break

    if center_id is None:
        raise ValueError("Could not find a center node satisfying distance constraints")

    return center_id


if __name__ == '__main__':
    print(solve())
