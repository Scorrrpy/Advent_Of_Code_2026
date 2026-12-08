import re
from math import isqrt
from pathlib import Path


def parse(text: str) -> tuple[str, int, int]:
    seed = re.search(r"Seed:\s*(\w+)", text)[1]
    start = int(re.search(r"Password start:\s*(\d+)", text)[1])
    length = int(re.search(r"Password length:\s*(\d+)", text)[1])
    return seed, start, length


def char_at(seed: str, i: int) -> str:
    """Letter at 0-based index i, without building the string.

    After k steps the string has len(seed) + k(k+1)/2 letters. Step k appends
    s[k-1 : 2k-1] reversed, so its j-th appended letter is s[2k-2-j]. That
    index is roughly sqrt of i, so the lookup chain collapses very quickly."""
    n = len(seed)
    while i >= n:
        r = i - n  # offset into the appended region
        k = (isqrt(8 * r + 1) - 1) // 2  # largest k with k(k+1)/2 <= r
        if k * (k + 1) // 2 <= r:
            k += 1  # i falls inside step k's block
        j = r - (k - 1) * k // 2
        src = 2 * k - 2 - j
        assert src < i, "seed too short for the algorithm"
        i = src
    return seed[i]


def password(seed: str, start: int, length: int) -> str:
    return "".join(char_at(seed, start - 1 + o) for o in range(length))


OFFSET = 100_000_000_000_000


def brute(seed: str, steps: int) -> str:
    s = seed
    for n in range(1, steps + 1):
        s += s[n - 1 : 2 * n - 1][::-1]
    return s


if __name__ == "__main__":
    assert brute("abcde", 11) == "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc"
    assert password("abcde", 60, 8) == "dceacbed"
    assert password("abcde", OFFSET + 60, 8) == "edebcaac"
    big = brute("abcde", 300)
    assert all(char_at("abcde", i) == c for i, c in enumerate(big))
    data = (Path(__file__).parent / "day8.txt").read_text()
    seed, start, length = parse(data)
    print("Part 1:", password(seed, start, length))
    print("Part 2:", password(seed, OFFSET + start, length))
