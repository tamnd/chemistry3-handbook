"""S15, Chapter 1, fig:gra-drop-shared. One drop of water, shared among all people."""

import math

from _s15 import COUNTS, MARK, WATER, box, link, page

from chb.figlib import FULL, figure, tint

N = 0.050 / 3.0e-23
assert f"{N:.2e}" == "1.67e+21" and f"{N / 8.2e9:.1e}" == "2.0e+11"


@figure("s15-01-drop-shared", size=(FULL, 2.2), kind="drawing",
        alt="A drop of water with 0.050 g on the left, an arrow to a box with 1.67 times 10 to the 21 molecules, and an arrow to a row of small people. Under each person: 2.0 times 10 to the 11 molecules.")
def drop(c):
    page(c, FULL, 2.2)
    r, x, y = 0.85, 1.6, 2.7
    side = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(150, 391, 10)]
    c.path([(x, y + 2.0), *side], closed=True, width=1.0, color=WATER, fill=tint(WATER, 0.75))
    c.text((x, y - 0.05), "0.050 g")
    c.text((x, 1.3), "one drop")
    a = box(c, 5.9, 2.9, 3.9, 1.4, "", colour=COUNTS, strong=True)
    c.label((5.9, 3.2), r"1.67 \times 10^{21}", pos="center")
    c.text((5.9, 2.65), "molecules")
    c.arrow((2.6, 2.9), (3.85, 2.9), color=MARK, width=1.2)
    c.text((3.2, 3.0), "count", pos="above", color=MARK, gap=2)
    b = box(c, 11.3, 1.1, 3.9, 1.4, "", colour=COUNTS, strong=True)
    c.label((11.3, 1.4), r"2.0 \times 10^{11}", pos="center")
    c.text((11.3, 0.85), "for each of us")
    for k in range(7):
        u = 9.55 + 0.58 * k
        c.circle((u, 4.25), 0.16, width=0.7, fill="white")
        c.path([(u - 0.2, 3.35), (u - 0.17, 3.95), (u + 0.17, 3.95), (u + 0.2, 3.35)], closed=True, width=0.7, fill=tint(MARK, 0.6), color=MARK)
    c.text((11.3, 4.85), "8.2 billion people")
    c.arrow((11.3, 3.2), (11.3, 1.9), color=MARK, width=1.2)
    link(c, a, b, "share", side=-1)
