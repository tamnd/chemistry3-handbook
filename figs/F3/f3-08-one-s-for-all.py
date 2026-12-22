"""F3, Chapter 8, fig:two-one-s-for-all. False alarms of two recipes, counted in simulated comparisons with a fixed seed."""

import math
import random

from _f3_08 import AIR, OTHER, limit_of_t, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

TIMES = 20000
LIMIT = {n: limit_of_t(0.05, n) for n in range(2, 16)}


def alarms(rng, few, many):
    """Of 100 comparisons of four readings (scatter few) with twelve (scatter many): alarms with one s and with two."""
    one = two = 0
    for _ in range(TIMES):
        a = [rng.gauss(0, few) for _ in range(4)]
        b = [rng.gauss(0, many) for _ in range(12)]
        ma, mb = sum(a) / 4, sum(b) / 12
        va, vb = sum((x - ma) ** 2 for x in a) / 3, sum((x - mb) ** 2 for x in b) / 11
        gap = abs(ma - mb)
        one += gap > LIMIT[14] * math.sqrt((3 * va + 11 * vb) / 14 * (1 / 4 + 1 / 12))
        p, q = va / 4, vb / 12
        nu = (p + q) ** 2 / (p * p / 3 + q * q / 11)
        k = min(int(nu), 13)
        two += gap > (LIMIT[k] + (nu - k) * (LIMIT[k + 1] - LIMIT[k])) * math.sqrt(p + q)
    return 100 * one / TIMES, 100 * two / TIMES


_rng = random.Random(250)
CASES = [(words, *alarms(_rng, few, many)) for words, few, many in (("10 : 1", 10, 1), ("3 : 1", 3, 1), ("1 : 1", 1, 1), ("1 : 3", 1, 3), ("1 : 10", 1, 10))]
assert f"{CASES[0][1]:.0f}" == "32" and CASES[4][1] < 1 and all(4 < c[2] < 7 for c in CASES) and 4.5 < CASES[2][1] < 5.5


@figure("f3-08-one-s-for-all", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="Five pairs of bars. With one common s the false alarms are 32, 23, 5, under 1 and under 1 of 100, as the scatter of the "
            "small group goes from ten times to a tenth of that of the large one. With two scatters they are always about 5 or 6.")
def one_s_for_all(c):
    f = ph.Frame(c, (-6, 38), (0, 10.4))
    for k, (words, one, two) in enumerate(CASES):
        y = 9.0 - 2 * k
        c.text(f(0, y - 0.4), words, pos="left")
        for z, v, colour in ((y, one, OTHER), (y - 0.75, two, AIR)):
            c.polygon([f(0, z - 0.34), f(v, z - 0.34), f(v, z + 0.34), f(0, z + 0.34)], fill=tint(colour, 0.2), color=colour, width=0.4)
            c.text(f(v, z), f"{v:.0f}" if v >= 0.95 else f"{v:.1f}", pos="right", size="footnotesize", color=colour)
    c.path([f(0, 0), f(0, 9.8)], width=0.8)
    c.path([f(5, 0), f(5, 9.8)], width=0.6, dash="dashed", color="muted")
    c.text(f(5, 0), "5 promised", pos="below", gap=3)
    c.text(f(16, 4.0), "one common $s$", pos="right", color=OTHER, gap=0)
    c.text(f(16, 2.9), "two scatters", pos="right", color=AIR, gap=0)
