"""P5, Chapter 6, fig:nmd-lab-result. The two dances, and the two bonds as their sum and their difference."""

import math

from _p5 import SHAKE, page, says

from chb.figlib import figure


def waves(n):
    return math.cos(2 * math.pi * 10 * n / 42), math.cos(2 * math.pi * 11 * n / 42)


for _n in range(43):
    _a, _b = waves(_n)
    assert abs(_a - (_b if _n % 2 == 0 else -_b)) < 1e-9
assert abs(sum(waves(21))) < 1e-9 and abs(waves(21)[0] - waves(21)[1] - 2) < 1e-9


@figure("p5-06-lab-sum-and-difference", size=(5.3, 3.2), kind="graph",
        alt="Four curves over 42 squares. The two dances A and B, with ten and eleven waves, keep their height. The first bond, A plus B, starts with the swing 2, comes to rest at square 21 and swings again. The second bond, A minus B, rests at 0 and 42 and swings with 2 at square 21. Points mark the squares.")
def result(c):
    page(c, 5.3, 3.2)
    x0, w = 3.0, 9.9 / 42
    rows = ((7.0, 0.42, "dance $A$, 10 waves", lambda a, b: a, False), (5.8, 0.42, "dance $B$, 11 waves", lambda a, b: b, False),
            (4.15, 0.42, "first bond, $A+B$", lambda a, b: a + b, True), (2.15, 0.42, "second bond, $A-B$", lambda a, b: a - b, True))
    for y, s, words, f, dots in rows:
        c.segment((x0, y), (x0 + 42 * w, y), color="light", width=0.7)
        c.path([(x0 + w * n / 10, y + s * f(*waves(n / 10))) for n in range(421)], color=SHAKE if dots else "ink", width=1.1)
        c.text((x0 - 0.15, y), r"\strut " + words, pos="left", size="small", gap=0)
        if dots:
            for n in range(43):
                c.circle((x0 + w * n, y + s * f(*waves(n))), 0.045, color="ink", width=0.4, fill="ink", layer=3)
    c.segment((x0 + 21 * w, 0.95), (x0 + 21 * w, 7.6), color="light", width=0.8, dash="dashed")
    c.segment((x0, 0.95), (x0 + 42 * w, 0.95), width=0.8)
    for n in (0, 21, 42):
        c.segment((x0 + w * n, 0.95), (x0 + w * n, 0.85), width=0.8)
        c.text((x0 + w * n, 0.83), rf"\strut {n}", pos="below", size="small", gap=0)
    c.text((x0 + 10.5 * w, 0.83), r"\strut square", pos="below", size="small", gap=0)
    says(c, x0 + 40 * w, 0.62, "computed")
