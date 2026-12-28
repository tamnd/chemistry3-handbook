"""T2, Chapter 5, fig:cnv-common-curve. f/8 from measured friction and j from the correlation for heat."""

import math

from _t2 import HEAT, says, words
from _t2_05 import INK, SHAPE, logs, mark, page, points

from chb.figlib import FULL, figure

DOTS = [(d, fluid, re, f / 8) for fluid, d, _, _, re, f in points() if fluid != "oil" and re > 4000]
assert len({d for d, *_ in DOTS}) == 5
SPREAD = [y / (0.023 * re**-0.2) - 1 for *_, re, y in DOTS]
assert round(100 * min(SPREAD)) == -5 and round(100 * max(SPREAD)) == 17


@figure("t2-05-common-curve", size=(FULL, 3.1), kind="graph",
        alt="Points for water and air in five pipes fall slowly from the left to the right. A line, computed for heat, runs through "
            "them.")
def views(c):
    page(c, FULL, 3.1)
    names = {0.001: "0.001", 0.002: "0.002", 0.003: "0.003", 0.005: "0.005"}
    g = logs(c, (1.7, 1.5, 10.0, 6.9), (3.5, 6), (-3, -2.15), "Reynolds number", r"\strut $f/8$ from friction, $j$ from heat", xs=(4, 5, 6),
             ys=[math.log10(v) for v in names], yword=lambda k: names[round(10**k, 3)])
    c.path([g(4000, 0.023 * 4000**-0.2), g(1e6, 0.023 * 1e6**-0.2)], color=HEAT, width=2.0)
    for d, fluid, re, y in DOTS:
        mark(c, g(re, y), SHAPE[d], INK[fluid])
    words(c, 10.3, 6.5, "points: friction in", pos="right")
    words(c, 10.3, 6.1, "water", pos="right", colour=INK["water"])
    words(c, 11.3, 6.1, "and air", pos="right", colour=INK["air"])
    words(c, 10.3, 5.2, "line: heat, from", pos="right", colour=HEAT)
    words(c, 10.3, 4.8, "the correlation", pos="right", colour=HEAT)
    for i, (d, shape) in enumerate((k, v) for k, v in SHAPE.items() if k != 101.3):
        mark(c, (10.45, 3.95 - 0.42 * i), shape, "ink")
        words(c, 10.7, 3.95 - 0.42 * i, f"{d:.0f} mm" if d > 100 else f"{d:.1f} mm", pos="right")
    says(c, 13.2, 0.35, "measured points and a computed line")
