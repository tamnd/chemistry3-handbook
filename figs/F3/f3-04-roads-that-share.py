"""F3, Chapter 4, fig:tru-roads-that-share. Six ways to nitrogen: three share the air, three do not."""

from _f3_04 import GAS, MEAN, READ, mean

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = [("air", "hot copper", "air, oxygen taken by copper"), ("air", "hot iron", "air, taken by iron"),
        ("air", "ferrous hydrate", "air, taken by iron(II) hydroxide"), ("nitric oxide", "hot iron", "from nitric oxide, NO"),
        ("nitrous oxide", "hot iron", "from nitrous oxide, N₂O"),
        ("ammonium nitrite", "hot iron", "from ammonium nitrite")]
M = [mean(GAS[a, b]) for a, b, _ in ROWS]
assert [round(m, 4) for m in M[:3]] == [2.3102, 2.3100, 2.3102] and max(M[:3]) - min(M[:3]) < 0.00022
AIR = [x for a, b, _ in ROWS[:3] for x in GAS[a, b]]
MADE = [x for a, b, _ in ROWS[3:] for x in GAS[a, b]]
assert len(AIR) == 12 and len(MADE) == 8 and round(mean(AIR), 4) == 2.3102 and round(mean(MADE), 4) == 2.2995
assert round(1000 * (mean(AIR) - mean(MADE)), 1) == 10.7


@figure("f3-04-roads-that-share", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Six rows of dots on an axis from 2.297 to 2.312 grams. The three rows of nitrogen from the air lie close "
            "together at 2.310 grams. The three rows of nitrogen from compounds scatter more and lie between 2.298 and 2.302 "
            "grams. Between the two groups is an empty space.")
def roads_that_share(c):
    f = ph.Frame(c, (2.2905, 2.3125), (0, 6.3))
    c.path([f(2.297, 0), f(2.312, 0)], width=0.8)
    for t in (2.298, 2.300, 2.302, 2.304, 2.306, 2.308, 2.310, 2.312):
        c.path([f(t, 0), f(t, 6.2)], color="light", width=0.5)
        c.text(f(t, 0), f"{t:.3f}", pos="below", gap=3)
    c.text(f(2.3045, -1.25), "mass of the gas in the same globe, g", pos="center")
    for k, ((a, b, words), m) in enumerate(zip(ROWS, M, strict=True)):
        y, colour = 5.7 - k, READ if a == "air" else MEAN
        c.text(f(2.2905, y), words, pos="right", gap=0, color=colour)
        for x in GAS[a, b]:
            c.point(f(x, y), color=colour, r=2.2)
        c.path([f(m, y - 0.32), f(m, y + 0.32)], color=colour, width=1.2)
