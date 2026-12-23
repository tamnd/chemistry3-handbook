"""F3, Chapter 8, fig:two-data-gap-of-each-choice. The gap of the globe for four choices of the fillings, on an axis with zero."""

from _f3_08 import COMPOUNDS, FROM_AIR, GAP, WEIGHINGS, gap_of

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SUMMER = [m for d, g, e, m in WEIGHINGS if d < "1893"]
ALL_AIR, ALL_MADE = ([m for d, g, e, m in WEIGHINGS if (g == "air") == air] for air in (True, False))
NO_JANUARY = [m for d, g, e, m in WEIGHINGS if g == "air" and d != "1894-01-01"]
assert [len(v) for v in (SUMMER, ALL_AIR, ALL_MADE, NO_JANUARY)] == [5, 14, 10, 13]
CHOICES = [("the fifteen", COMPOUNDS, FROM_AIR), ("and the air of 1892", COMPOUNDS, FROM_AIR + SUMMER), ("all 24", ALL_MADE, ALL_AIR),
           ("all but 1 January", ALL_MADE, NO_JANUARY)]
GAPS = [[1000 * v for v in gap_of(a, b)[:2]] for _, a, b in CHOICES]
assert [f"{g:.2f} {u:.2f}" for g, u in GAPS] == ["10.64 0.49", "10.69 0.49", "10.52 0.43", "10.41 0.42"]


@figure("f3-08-data-gap-of-each-choice", size=(FULL, 1.7), aspect="auto", kind="graph",
        alt="Four dots with short bars in four rows, on an axis from 0 to 12 milligrams. They stand almost under one another: 10.64, 10.69, 10.52 and 10.41 "
            "milligrams, each with a bar of about half a milligram to both sides. Zero is far to the left.")
def gap_of_each_choice(c):
    f = ph.Frame(c, (-4.6, 13.2), (-1.25, 4.1))
    c.path([f(0, 0), f(12.3, 0)], width=0.8)
    for v in range(0, 13, 2):
        c.tick(f(v, 0))
        c.text(f(v, 0), str(v), pos="below", gap=3)
    c.path([f(0, 0), f(0, 4)], color="muted", width=0.7, dash="dashed")
    c.text(f(0.2, 0.55), "no gap", pos="right", gap=0, color="muted")
    c.text(f(6, -1.15), "gap, mg", pos="center")
    for (words, _, _), (g, u), y in zip(CHOICES, GAPS, (3.6, 2.7, 1.8, 0.9), strict=True):
        c.text(f(-0.25, y), words, pos="left", gap=0)
        c.path([f(g - u, y), f(g + u, y)], color=GAP, width=1.3)
        c.point(f(g, y), color=GAP, r=2.4)
        c.text(f(g + u, y), f"{g:.2f}", pos="right", gap=4, color=GAP)
