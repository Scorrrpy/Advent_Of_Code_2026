from pathlib import Path


def min_instructions(barcode: str) -> int:
    """Smallest period p such that all known colors at positions i ≡ j (mod p) agree."""
    n = len(barcode)
    for p in range(1, n + 1):
        slots: dict[int, str] = {}
        if all(slots.setdefault(i % p, ch) == ch for i, ch in enumerate(barcode) if ch != "?"):
            return p
    return 1  # empty barcode


def part1(barcodes: list[str]) -> int:
    return sum(min_instructions(b) for b in barcodes)


def part2(barcodes: list[str]) -> int:
    """The lines are really one barcode split by stray newlines."""
    return min_instructions("".join(barcodes))


EXAMPLE = "rgbrgbrgbr\n?rv\no??v???y\n??bg?v??\n??b?????\n???"
EXAMPLE_2 = "rro??\n?g\n?g???\n??r?????\n??g?\n??\nyy?v?o\n???v\nb?g??\n?y??v?or\n????r?o\n??\n?????\n?r??v?r"


if __name__ == "__main__":
    assert [min_instructions(b) for b in EXAMPLE.split("\n")] == [3, 2, 5, 4, 1, 1]
    assert part1(EXAMPLE.split("\n")) == 16
    assert part2(EXAMPLE_2.split("\n")) == 16
    print("Examples pass")

    lines = (Path(__file__).parent / "day4.txt").read_text().splitlines()
    barcodes = [line.strip() for line in lines if line.strip()]
    if any(set(b) - set("roygbv?") for b in barcodes):
        raise SystemExit("day4.txt doesn't look like barcode input (still Day 3's grid?)")
    print("Part 1:", part1(barcodes))
    print("Part 2:", part2(barcodes))
