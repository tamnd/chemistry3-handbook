"""F3, Chapter 9, fig:fit-more-standards-or-more-readings. The three pieces of doubt of a read-back for four plans."""

import math

from _f3_09 import LINE, READ, REST, near, tint

from chb.figlib import FULL, figure

# (words, readings of the unknown, standards, distance squared over Sxx)
PLANS = [("5 standards, unknown read once", 1, 5, 0), ("10 standards, unknown read once", 1, 10, 0),
         ("5 standards, unknown read 6 times", 6, 5, 0), ("the same, unknown at the end", 6, 5, 4 / 10)]
assert sum((k - 2) ** 2 for k in range(5)) == 10                      # five even steps: the end is 2 steps from the middle
ROOTS = [math.sqrt(1 / m + 1 / n + far) for _, m, n, far in PLANS]
assert [round(v, 2) for v in ROOTS] == [1.10, 1.05, 0.61, 0.88]


@figure("f3-09-more-standards-or-more-readings", size=(FULL, 1.9), kind="graph",
        alt="Four bars, cut into pieces for the reading of the unknown, for the number of standards and for the distance from the "
            "middle. Five standards and one reading: 1 and 0.2, uncertainty 1.10. Ten standards: 1 and 0.1, 1.05. Five "
            "standards and six readings: 0.17 and 0.2, 0.61. The same at the end of the range: 0.4 more, 0.88.")
def plans(c):
    k = 5.2
    parts = [(REST, 0.55), (LINE, 0.55), (READ, 0.45)]
    for i, ((words, m, n, far), root) in enumerate(zip(PLANS, ROOTS, strict=True)):
        y = -0.95 * i
        c.text((-0.15, y), words, pos="left", gap=0)
        x = 0.0
        for (col, light), v in zip(parts, (1 / m, 1 / n, far), strict=True):
            if v:
                c.polygon([(x, y - 0.29), (x + k * v, y - 0.29), (x + k * v, y + 0.29), (x, y + 0.29)], fill=tint(col, light), color=col, width=0.6)
            x += k * v
        c.label((x + 0.15, y), rf"{root:.2f}\,u/B", pos="right", gap=0)
    y = -0.95 * 4 - 0.05
    for x, (col, light), words in zip((-4.6, 0.0, 3.4), parts, ("reading of the unknown", "number of standards", "distance from the middle"), strict=True):
        c.polygon([(x, y - 0.14), (x + 0.3, y - 0.14), (x + 0.3, y + 0.14), (x, y + 0.14)], fill=tint(col, light), color=col, width=0.6)
        c.text((x + 0.42, y), words, pos="right", gap=0, size="footnotesize")
    assert near(1 / 6 + 1 / 5, 0.367, 3)
