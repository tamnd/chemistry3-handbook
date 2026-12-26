"""B1, Chapter 8, fig:mmk-valley. The sum of the squares of the 29 misses for each pair of K_M and r_max."""

import numpy as np
from _b1 import PROTEIN, page, tint
from _b1_03 import graph
from _b1_08 import KM, RMAX, crossing, dot, lowest, plain, say, squares
from chb.figlib import FULL, figure

BEST = squares(KM, RMAX)
LEVELS = ((0.03, 0.88), (0.02, 0.76), (0.0125, 0.58), (BEST * 28 / 27, 0.25))            # the last one: one standard error away


def loop(level):
    """The closed line on which the sum of the squares has this value."""
    def depth(km):
        r = lowest(lambda v: squares(km, v), 0.3, 1.5, 28)
        return r, squares(km, r) - level
    first, last = crossing(lambda k: depth(k)[1], 2.0, KM, 22), crossing(lambda k: depth(k)[1], KM, 45.0, 22)
    low, high = [], []
    for u in np.linspace(0, np.pi, 34)[1:-1]:
        km = (first + last) / 2 - (last - first) / 2 * np.cos(u)
        r = depth(km)[0]
        low.append((km, crossing(lambda v, km=km: squares(km, v) - level, 0.2, r, 26)))
        high.append((km, crossing(lambda v, km=km: squares(km, v) - level, r, 1.8, 26)))
    return [(first, depth(first)[0]), *high, (last, depth(last)[0]), *low[::-1]]


@figure("b1-08-valley-of-the-fit", size=(FULL, 3.2), kind="graph",
        alt="A map with K M to the right and r max upwards. Four closed lines lie inside each other, long and narrow, and lean to the right. In the middle is the best pair at 16.4 and 0.76. A dashed line "
            "from below left to above right through the best pair is steeper than the valley.")
def draw(c):
    page(c, FULL, 3.2)
    at = graph(c, 1.4, 1.35, 11.4, 5.9, (4, 32), (0.45, 1.1), range(5, 31, 5), (0.5, 0.6, 0.7, 0.8, 0.9, 1.0), r"$K_\mathrm{M}$ in mmol/L", r"$r_\mathrm{max}$ in mmol/(L min)", fx=plain, fy=lambda v: f"{v:.1f}")
    for level, k in LEVELS:
        line = loop(level)
        c.polygon([at(*p) for p in line], fill=tint(PROTEIN, k), color=PROTEIN, width=1.0)
        if level > 0.0105:
            say(c, at(*line[33]), f"{level:g}", colour=PROTEIN)
        else:
            assert abs((line[33][0] - line[0][0]) / 2 - 1.25) < 0.15
    ends = [km for km in (4, 32) if 0.45 <= km * RMAX / KM <= 1.1] or [0.45 * KM / RMAX, 1.1 * KM / RMAX]
    c.segment(at(ends[0], ends[0] * RMAX / KM), at(ends[-1], ends[-1] * RMAX / KM), width=1.2, dash="dashed")
    dot(c, at(KM, RMAX), "ink", 0.1)
    c.text(at(12.0, 0.5), r"$r_\mathrm{max}/K_\mathrm{M} = 0.046$ 1/min", pos="right", gap=3)
