"""T2, Chapter 9, fig:dst-vacuum-for-tender-things. The boiling points of benzene and toluene against the pressure."""

import math

from _t2 import says
from _t2_09 import FULL, GREY, MOLECULES, STILL, boiling_pressure, dot, graph, page, words

from chb.figlib import figure


def point(bar, which):
    """The boiling point in °C."""
    a, b = 250.0, 450.0
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if boiling_pressure(m, which) < bar else (a, m)
    return a - 273.15


PAIRS = [(p, point(p, "benzene"), point(p, "toluene")) for p in (0.1, 1.01325)]
assert [round(v, 1) for _, a, b in PAIRS for v in (a, b)] == [20.0, 45.3, 80.1, 110.6]


@figure("t2-09-vacuum-for-tender-things", size=(FULL, 3.4), kind="graph",
        alt="Two curves of the boiling point against the pressure from 0.05 to 3 bar on an axis of factors. Benzene goes from 20 degrees at 0.1 "
            "bar to 80 degrees at one bar, toluene from 45 to 111 degrees.")
def views(c):
    page(c, FULL, 3.4)
    lg = math.log10
    ticks = [0.05, 0.1, 0.2, 0.5, 1, 2]
    g = graph(c, (1.5, 1.4, 10.6, 7.3), (lg(0.05), lg(3)), (0, 150), [lg(t) for t in ticks], [0, 25, 50, 75, 100, 125, 150], "pressure in bar",
              "boiling point in °C", xticklabels=[f"{t:g}" for t in ticks])
    for which, ink in (("benzene", MOLECULES), ("toluene", STILL)):
        c.path([g(lg(0.05) + (lg(3) - lg(0.05)) * i / 80, point(10 ** (lg(0.05) + (lg(3) - lg(0.05)) * i / 80), which)) for i in range(81)], color=ink, width=1.8)
        words(c, *g(lg(3) + 0.02, point(3, which)), which, pos="right", colour=ink)
    for p, a, b in PAIRS:
        c.path([g(lg(p), 0), g(lg(p), b)], color=GREY, width=0.9, dash="dashed")
        for v, ink, s in ((a, MOLECULES, -0.28), (b, STILL, 0.3)):
            dot(c, g(lg(p), v), ink)
            words(c, g(lg(p), v)[0] + (0.12 if s < 0 else -0.12), g(0, v)[1] + s, f"{v:.0f} °C", pos="right" if s < 0 else "left")
    says(c, 13.2, 7.8, "computed")
