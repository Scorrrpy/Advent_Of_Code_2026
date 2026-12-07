from pathlib import Path


def part1(grid: list[str]) -> int:
    """Count grid-aligned squares whose four corners are all trees."""
    trees = {(r, c) for r, line in enumerate(grid) for c, ch in enumerate(line) if ch == "#"}
    height = len(grid)
    width = max((len(line) for line in grid), default=0)
    count = 0
    for r, c in trees:
        for s in range(1, min(height - r, width - c)):
            if (r, c + s) in trees and (r + s, c) in trees and (r + s, c + s) in trees:
                count += 1
    return count


def part2(grid: list[str]) -> int:
    """Count squares at any rotation whose four corners are all trees.

    Every ordered pair of trees is tried as one side (a -> b) of a square; the
    side is rotated 90 degrees to get the other two corners. Each square is found
    once per side when walking around it in that fixed turning direction, so 4x.
    """
    trees = [(r, c) for r, line in enumerate(grid) for c, ch in enumerate(line) if ch == "#"]
    tree_set = set(trees)
    count = 0
    for ar, ac in trees:
        for br, bc in trees:
            dr, dc = br - ar, bc - ac
            if (dr or dc) and (br + dc, bc - dr) in tree_set and (ar + dc, ac - dr) in tree_set:
                count += 1
    return count // 4


EXAMPLES = [
    ("#...#\n.....\n.....\n.....\n#...#", 1),
    (".#..#\n.....\n.....\n.#..#", 1),
    (".....\n.....\n.....\n.##..\n.##..\n.....", 1),
    ("#.###\n.##.#\n##.##\n.#.#.\n.##.#", 1),
    ("#..#\n.##.\n.##.\n#..#", 2),
    ("#...#\n.....\n..#.#\n.....\n#.#.#", 2),
    ("#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#", 2),
    (".##..\n.##.#\n.....\n#.##.\n..##.", 2),
    ("#.#.#\n.....\n#.#.#\n.....\n#.#.#", 5),
    ("#####\n#####\n#####\n#####\n#####", 30),
]

EXAMPLES_2 = [
    ("#...#\n.....\n.....\n.....\n#...#", 1),
    (".#...\n....#\n.....\n#....\n...#.", 1),
    ("..#..\n.....\n#...#\n.....\n..#..", 1),
    ("....#..\n.......\n#......\n.......\n......#\n.......\n..#....", 1),
    ("#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#", 6),
    ("..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..", 6),
    ("#.###\n.##.#\n##.##\n.#.#.\n.##.#", 5),
    ("\n".join(["#######"] * 7), 196),
]


if __name__ == "__main__":
    for part, solve, examples in ((1, part1, EXAMPLES), (2, part2, EXAMPLES_2)):
        for i, (text, want) in enumerate(examples, 1):
            got = solve(text.split("\n"))
            assert got == want, f"part {part} example {i}: got {got}, want {want}"
    print("All examples pass")

    grid = (Path(__file__).parent / "day3.txt").read_text().splitlines()
    grid = [line for line in grid if line.strip()]
    print("Part 1:", part1(grid))
    print("Part 2:", part2(grid))
