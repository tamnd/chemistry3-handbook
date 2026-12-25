"""P6, Chapter 13, fig:nei-alloy. A net of cubes with their middles, filled in order and by chance."""

from _p6_13 import BACK, FULL, GREY, WAY, page, random, words
from chb.figlib import figure


def at(x0, p):
    """An oblique view: x to the right, y up, z to the back."""
    return x0 + 2.0 * p[0] + 0.86 * p[2], 0.95 + 2.0 * p[1] + 0.52 * p[2]


@figure("p6-13-problem-alloy", size=(FULL, 2.8), kind="crystal",
        alt="Two blocks of two by two by two cubes with an atom at each corner and in each middle. Left all corners have metal A, "
            "blue, and all middles metal B, brown. Right the two metals sit on all places by chance.")
def f(c):
    page(c, FULL, 2.8)
    corners = [(i, j, k) for i in range(3) for j in range(3) for k in range(3)]
    middles = [(i + 0.5, j + 0.5, k + 0.5) for i in range(2) for j in range(2) for k in range(2)]
    rnd = random.Random(5)
    lot = ["A"] * 18 + ["B"] * 17
    rnd.shuffle(lot)
    for x0, name, kinds in ((0.6, "in order", ["A"] * 27 + ["B"] * 8), (7.5, "by chance", lot)):
        for p in corners:
            for d in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
                q = tuple(a + b for a, b in zip(p, d))
                if max(q) <= 2:
                    c.segment(at(x0, p), at(x0, q), color=GREY, width=0.6, layer=BACK)
        for p, kind in sorted(zip(corners + middles, kinds), key=lambda v: -v[0][2]):
            c.circle(at(x0, p), 0.2, color="ink", fill=WAY if kind == "A" else "#F0A35E", width=0.7)
        words(c, x0 + 2.85, 0.35, name)
    for x, kind in ((5.55, "A"), (6.75, "B")):
        c.circle((x, 0.35), 0.17, color="ink", fill=WAY if kind == "A" else "#F0A35E", width=0.7)
        words(c, x + 0.25, 0.35, kind, pos="right")
