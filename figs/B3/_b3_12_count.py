"""Follows every strand of a PCR from one double strand (B3 Chapter 12). A strand is (kind, first, last, up): old, long or short; up strands run to the right.

    rounds(3)[-1]        the double strands after three cycles, each a pair (pattern, new strand)
    count(rounds(3)[-1]) {"old": 2, "long": 6, "short": 8, "both set": 2}
"""

LEFT, RIGHT, END = 0.32, 0.68, 1.0                  # the places of the two primers on a piece from 0 to 1


def copy(strand):
    kind, a, b, up = strand
    if up:                                           # the blue primer sits at RIGHT and writes to the left end of the pattern
        return ("short" if a == LEFT else "long", a, RIGHT, False)
    return ("short" if b == RIGHT else "long", LEFT, b, True)


def rounds(n):
    now = [(("old", 0.0, END, True), ("old", 0.0, END, False))]
    out = [now]
    for _ in range(n):
        now = [(s, copy(s)) for pair in now for s in pair]
        out.append(now)
    return out


def count(pairs):
    kinds = [s[0] for p in pairs for s in p]
    out = {k: kinds.count(k) for k in ("old", "long", "short")}
    out["both set"] = sum(p[0][0] == p[1][0] == "short" for p in pairs)
    return out


for _n, _pairs in enumerate(rounds(8)):
    _c = count(_pairs)
    if _n and (_c["old"], _c["long"], _c["both set"], len(_pairs)) != (2, 2 * _n, 2**_n - 2 * _n, 2**_n):
        raise ValueError(f"cycle {_n}: the count by hand does not agree with the program")
