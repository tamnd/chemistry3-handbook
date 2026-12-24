"""B1, Chapter 5, fig:fld-pairs. All 105 ways to close eight cysteines to four bridges, as a tree."""

import math

from _b1 import PROTEIN, STRUT, page
from _b1_05 import BRIDGES
from chb.figlib import FULL, figure

CYS = (26, 40, 58, 65, 72, 84, 95, 110)
XS = (1.0, 3.9, 6.8, 9.7, 11.6)
LOW, HIGH = 0.75, 7.45


def ways(free):
    """All sets of pairs. The first free cysteine takes each of the others in turn."""
    if not free:
        return [()]
    return [((free[0], b), *rest) for b in free[1:] for rest in ways([k for k in free[1:] if k != b])]


@figure("b1-05-hundred-and-five", size=(FULL, 3.45), kind="drawing",
        alt="A tree that grows from left to right. From one point seven branches go out, for the partners 40, 58, 65, 72, 84, 95 and 110 of cysteine 26. Each one splits into five, each of these into three, and each of "
            "these goes on as one line. At the right edge there are 105 ends. One path is thick: 26 with 84, 40 with 95, 58 with 110, 65 with 72.")
def draw(c):
    page(c, FULL, 3.45)
    every = ways(list(CYS))
    assert len(every) == 105 == math.factorial(8) // (2 ** 4 * 24)
    native = tuple(sorted(BRIDGES))
    assert every.count(native) == 1

    def y(way, depth):
        same = [k for k, w in enumerate(every) if w[:depth] == way[:depth]]
        return HIGH - (HIGH - LOW) * (sum(same) / len(same)) / 104
    done = set()
    for way in every:
        for d in range(4):
            if way[:d + 1] not in done:
                done.add(way[:d + 1])
                c.segment((XS[d], y(way, d)), (XS[d + 1], y(way, d + 1)), color="muted", width=(1.0, 0.7, 0.45, 0.45)[d])
    p = [(XS[d], y(native, d)) for d in range(5)]
    c.path(p, color="white", width=5.0)
    c.path(p, color=PROTEIN, width=3.2)
    for way in {w[:1]: w for w in every}.values():
        here = way[:1] == native[:1]
        c.circle((XS[1], y(way, 1)), 0.23, n=40, fill="white", color=PROTEIN if here else "muted", width=1.6 if here else 0.7)
        c.text((XS[1], y(way, 1)), str(way[0][1]), pos="center")
    c.circle(p[0], 0.23, n=40, fill="white", color=PROTEIN, width=1.6)
    c.text(p[0], "26", pos="center")
    for d in (2, 3, 4):
        c.circle(p[d], 0.07, n=24, fill=PROTEIN, color=None)
    for d, (a, words) in enumerate(((7, "7 partners"), (5, "then 5"), (3, "then 3"), (1, "then 1"))):
        c.text(((XS[d] + XS[d + 1]) / 2, 8.25), STRUT + words)
        assert len({w[:d + 1] for w in every}) == (7, 35, 105, 105)[d] and a == 7 - 2 * d
    c.text((XS[4] + 0.12, p[4][1]), STRUT + "native", pos="right", color=PROTEIN, gap=2)
    c.text((XS[4], 0.32), STRUT + "105 ends", color="mutedtext")
    for d in (1, 2, 3):
        c.text((XS[d], 0.32), STRUT + str((7, 35, 105)[d - 1]), color="mutedtext")
