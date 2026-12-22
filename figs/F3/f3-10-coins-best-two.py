"""F3, Chapter 10, fig:odd-coins-best-two. All 27 sets of three readings from a die, and two answers for each."""

from fractions import Fraction
from itertools import product

from _f3_10 import FAR, READ, near

from chb.figlib import FULL, figure

SETS = list(product((-1, 0, 1), repeat=3))


def pairs(s):
    """The means of the closest pairs; two of them when both gaps are equal."""
    a, b, d = sorted(s)
    out = []
    if b - a <= d - b:
        out.append(Fraction(a + b, 2))
    if d - b <= b - a:
        out.append(Fraction(b + d, 2))
    return sorted(set(out))


def heaps(values):
    return {v: values.count(v) for v in sorted(set(values))}


ALL = heaps([Fraction(sum(s), 3) for s in SETS])
_tied = [s for s in SETS if len(pairs(s)) == 2]
_flip = iter([0, 1] * 3)
BEST = heaps([pairs(s)[0] if len(pairs(s)) == 1 else pairs(s)[next(_flip)] for s in SETS])
assert len(SETS) == 27 and len(_tied) == 6 and list(ALL.values()) == [1, 3, 6, 7, 6, 3, 1] and list(BEST.values()) == [7, 3, 7, 3, 7]
assert sum(v * v * n for v, n in ALL.items()) == 6 and sum(v * v * n for v, n in BEST.items()) == Fraction(31, 2)
assert near(float(Fraction(6, 27)) ** 0.5, 0.47, 2) and near((15.5 / 27) ** 0.5, 0.76, 2)


@figure("f3-10-coins-best-two", size=(FULL, 3.1), kind="graph",
        alt="Two dot heaps over a line from minus 1 to 1. The mean of all three: 1, 3, 6, 7, 6, 3 and 1 sets at minus 1, minus two thirds and so "
            "on, highest at 0. The mean of the best two: 7 sets at minus 1, 3 at minus one half, 7 at 0, 3 at one half and 7 at 1.")
def coins_best_two(c):
    def x(v):
        return 3.9 * float(v)
    for row, (heap, colour, words, off) in enumerate(((ALL, READ, "mean of all three", 0.47), (BEST, FAR, "mean of the best two", 0.76))):
        y = 3.1 - 3.1 * row
        c.segment((x(-1.15), y), (x(1.15), y), width=0.6)
        for v, n in heap.items():
            for k in range(n):
                c.point((x(v), y + 0.17 + 0.3 * k), color=colour, r=3.2)
        c.text((x(1.3), y + 1.5), words, pos="right", color=colour, gap=0)
        c.text((x(1.3), y + 1.0), f"typically {off} off", pos="right", gap=0)
        c.segment((x(0), y - 0.12), (x(0), y), width=0.6)
        if row:
            for v, w in ((-1, "-1"), (0, "0"), (1, "1")):
                c.tick((x(v), y))
                c.label((x(v), y), w, pos="below", size="footnotesize", tick=True)
            c.text((x(0), y - 0.8), "answer (the truth is 0)", pos="center", gap=0)
