"""F3, Chapter 9, fig:fit-where-to-put-ten. Four plans for ten readings between 1 and 10 mL, with the uncertainty of the slope."""

import math
from collections import Counter

from _f3_09 import LINE, READ, near

from chb.figlib import FULL, figure

U = 0.058                                                             # g, the scatter of one reading
PLANS = [("spread evenly", list(range(1, 11))), ("half at each end", [1] * 5 + [10] * 5), ("ends and middle", [1] * 4 + [5.5] * 2 + [10] * 4),
         ("crowded in the middle", [4] * 3 + [5] * 2 + [6] * 2 + [7] * 3)]


def sxx(xs):
    m = sum(xs) / len(xs)
    return sum((x - m) ** 2 for x in xs)


WIDTH = [sxx(p) for _, p in PLANS]
ERROR = [U / math.sqrt(v) for v in WIDTH]
assert WIDTH == [82.5, 202.5, 162, 14.5] and [round(v, 4) for v in ERROR] == [0.0064, 0.0041, 0.0046, 0.0152]
assert near(ERROR[0] / ERROR[1], 1.57, 2)


@figure("f3-09-where-to-put-ten", size=(FULL, 2.7), kind="graph",
        alt="Four plans as dots on a scale from 1 to 10 millilitres. Spread evenly: uncertainty of the slope 0.0064 grams per "
            "millilitre. Half at each end: 0.0041. Four at each end and two in the middle: 0.0046. Crowded between 4 and 7: 0.0152.")
def where(c):
    def x(v):
        return 0.62 * v

    for i, ((name, xs), e) in enumerate(zip(PLANS, ERROR, strict=True)):
        y = -1.45 * i
        assert len(xs) == 10
        c.segment((x(0.5), y), (x(10.5), y), width=0.6)
        for v, n in Counter(xs).items():
            for j in range(n):
                c.point((x(v), y + 0.14 + 0.2 * j), color=READ, r=2.3)
        c.text((x(0.5) - 0.25, y + 0.3), name, pos="left", gap=0)
        c.polygon([(7.4, y), (7.4 + 230 * e, y), (7.4 + 230 * e, y + 0.42), (7.4, y + 0.42)], fill=LINE, color=LINE, width=0.3)
        c.label((7.4 + 230 * e + 0.15, y + 0.21), f"{e:.4f}", pos="right", gap=0)
    y = -1.45 * 3
    for v in (1, 4, 7, 10):
        c.tick((x(v), y))
        c.label((x(v), y), str(v), pos="below", tick=True)
    c.text((x(5.5), y - 0.55), "mark of the syringe in mL", pos="below")
    c.label((8.9, y - 0.55), r"u_B \text{ in g/mL}", pos="below", color=LINE)
