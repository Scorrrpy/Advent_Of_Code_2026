from collections import deque
from math import isqrt
from pathlib import Path


def parse(text: str) -> dict[str, set[str]]:
    graph: dict[str, set[str]] = {}
    for line in text.strip().splitlines():
        light, _, others = line.strip().partition("-")
        for other in filter(None, others.split(",")):
            graph.setdefault(light, set()).add(other)
            graph.setdefault(other, set()).add(light)
    return graph


def bfs(graph: dict[str, set[str]], start: str) -> dict[str, int]:
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for nxt in graph[node]:
            if nxt not in dist:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    return dist


def middle(graph: dict[str, set[str]]) -> str:
    """In an n×n grid the four corners are the only degree-2 lights, and the
    centre is the only light at distance (n-1) from all four of them."""
    n = isqrt(len(graph))
    assert n * n == len(graph) and n % 2 == 1, "expected an odd square grid"
    if n == 1:
        return next(iter(graph))
    corners = [node for node, nbrs in graph.items() if len(nbrs) == 2]
    assert len(corners) == 4
    dists = [bfs(graph, c) for c in corners]
    (centre,) = [node for node in graph if all(d[node] == n - 1 for d in dists)]
    return centre


def layout(graph: dict[str, set[str]]) -> dict[str, tuple[int, int]]:
    """Grid coordinates in some arbitrary orientation. With corner A at (0, 0)
    and an adjacent corner B at (0, n-1): dist_A = r + c, dist_B = r + (n-1-c)."""
    n = isqrt(len(graph))
    corners = [node for node, nbrs in graph.items() if len(nbrs) == 2]
    da = bfs(graph, corners[0])
    b = next(c for c in corners[1:] if da[c] == n - 1)
    db = bfs(graph, b)
    return {
        node: ((da[node] + db[node] - (n - 1)) // 2, (da[node] - db[node] + (n - 1)) // 2)
        for node in graph
    }


# The 8 rotations/reflections of the plane.
SYMMETRIES = [
    lambda x, y: (x, y), lambda x, y: (-y, x), lambda x, y: (-x, -y), lambda x, y: (y, -x),
    lambda x, y: (-x, y), lambda x, y: (y, x), lambda x, y: (x, -y), lambda x, y: (-y, -x),
]


def position(graph, anchors: dict[str, tuple[int, int]], target: str) -> tuple[int, int]:
    """Find the rotation/flip + translation that puts each anchor light at its
    given coordinates, then apply it to the target light."""
    local = layout(graph)
    first = next(iter(anchors))
    for sym in SYMMETRIES:
        fx, fy = sym(*local[first])
        dx, dy = anchors[first][0] - fx, anchors[first][1] - fy

        def place(node):
            x, y = sym(*local[node])
            return x + dx, y + dy

        if all(place(node) == xy for node, xy in anchors.items()):
            return place(target)
    raise ValueError("no orientation matches the anchors")


EXAMPLE = "7-8\n6-9,8\n1-4,6\n5-7,6,2\n9-2,4\n3-1\n8-3"


if __name__ == "__main__":
    assert middle(parse(EXAMPLE)) == "6"
    assert position(parse(EXAMPLE), {"1": (11, 20), "2": (10, 22), "3": (12, 20)}, "7") == (12, 22)
    data = (Path(__file__).parent / "day6.txt").read_text()
    graph = parse(data)
    print("Part 1:", middle(graph))
    x, y = position(graph, {"1": (47, 30), "2": (29, 59), "3": (56, 35)}, "2026")
    print(f"Part 2: {x},{y}")
