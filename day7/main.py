import re
from fractions import Fraction
from pathlib import Path

Point = tuple[Fraction, Fraction]


def parse(text: str) -> dict[str, tuple]:
    rules: dict[str, tuple] = {}
    for line in text.strip().splitlines():
        if m := re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line.strip()):
            rules[m[1]] = ("at", int(m[2]), int(m[3]))
        elif m := re.fullmatch(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line.strip()):
            rules[m[1]] = ("from", int(m[2]), int(m[3]), m[4])
        elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line.strip()):
            rules[m[1]] = ("between", m[2], m[3])
        else:
            raise ValueError(f"cannot parse: {line!r}")
    return rules


def locate(rules: dict[str, tuple], name: str) -> Point:
    """Resolve only what `name` depends on (lazily, so unrelated or broken
    instructions are never touched). Iterative to avoid deep recursion."""
    known: dict[str, Point] = {}
    stack = [name]
    while stack:
        cur = stack[-1]
        if cur in known:
            stack.pop()
            continue
        rule = rules[cur]
        deps = {"at": (), "from": (rule[-1],), "between": rule[1:]}[rule[0]]
        missing = [d for d in deps if d not in known]
        if missing:
            if any(d in stack for d in missing):
                raise ValueError(f"cycle involving {cur}")
            stack.extend(missing)
            continue
        if rule[0] == "at":
            known[cur] = (Fraction(rule[1]), Fraction(rule[2]))
        elif rule[0] == "from":
            bx, by = known[rule[3]]
            known[cur] = (bx + rule[1], by + rule[2])
        else:
            (ax, ay), (bx, by) = known[rule[1]], known[rule[2]]
            known[cur] = ((ax + bx) / 2, (ay + by) / 2)
        stack.pop()
    return known[name]


def parse_all(text: str) -> list[tuple]:
    """Every instruction as a (name, rule) pair, keeping repeated definitions."""
    return [rule for line in text.strip().splitlines() for rule in parse(line).items()]


def solve_linear(rules: list[tuple]) -> dict[str, Point]:
    """Local propagation isn't enough for part 2: some locations are only pinned
    down by combining several equations. Each axis is an independent linear
    system, so solve it exactly with Gauss-Jordan elimination over Fractions and
    return every location whose value is fully determined."""
    one = Fraction(1)
    per_axis = []
    for axis in (0, 1):
        pivots: dict[str, tuple[dict[str, Fraction], Fraction]] = {}
        for name, rule in rules:
            eq: dict[str, Fraction] = {}

            def add(var: str, coef: Fraction) -> None:
                eq[var] = eq.get(var, 0) + coef

            if rule[0] == "at":  # name = c
                add(name, one)
                rhs = Fraction(rule[1 + axis])
            elif rule[0] == "from":  # name - base = d
                add(name, one)
                add(rule[3], -one)
                rhs = Fraction(rule[1 + axis])
            else:  # 2*name - a - b = 0
                add(name, 2 * one)
                add(rule[1], -one)
                add(rule[2], -one)
                rhs = Fraction(0)
            # Reduce against existing pivots.
            for var, (peq, prhs) in pivots.items():
                if eq.get(var):
                    f = eq[var]
                    for k, v in peq.items():
                        eq[k] = eq.get(k, 0) - f * v
                    rhs -= f * prhs
            eq = {k: v for k, v in eq.items() if v}
            if not eq:
                if rhs:
                    raise ValueError(f"inconsistent instruction for {name}")
                continue
            var = min(eq)
            f = eq[var]
            eq = {k: v / f for k, v in eq.items()}
            rhs /= f
            # Eliminate the new pivot from all existing rows.
            for pvar, (peq, prhs) in pivots.items():
                if peq.get(var):
                    g = peq[var]
                    for k, v in eq.items():
                        peq[k] = peq.get(k, 0) - g * v
                    pivots[pvar] = ({k: v for k, v in peq.items() if v}, prhs - g * rhs)
            pivots[var] = (eq, rhs)
        per_axis.append({var: rhs for var, (eq, rhs) in pivots.items() if len(eq) == 1})
    xs, ys = per_axis
    return {name: (xs[name], ys[name]) for name in xs.keys() & ys.keys()}


def fmt(p: Point) -> str:
    return ",".join(str(v) for v in p)


EXAMPLE = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""


if __name__ == "__main__":
    assert fmt(locate(parse(EXAMPLE), "SHOVEL")) == "10185,13797"
    data = (Path(__file__).parent / "day7.txt").read_text()
    print("Part 1:", fmt(locate(parse(data), "SHOVEL")))
    solved = solve_linear(parse_all(data))
    assert fmt(solved["SHOVEL"]) == fmt(locate(parse(data), "SHOVEL"))
    print("Part 2:", fmt(solved["X"]))
