"""F3, Chapter 7, fig:rep-opening. Four weighings of nitrogen and three bars of three lengths around one mean."""

from _f3_07 import FOUR, MEAN, RANGE, READ, SPREAD, T95, M, S, U, ruler

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f3-07-opening", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="A line of masses from 2.297 to 2.303 grams. Above it are four dots, at 2.29816, 2.29890, 2.30143 and 2.30182 grams. "
            "Under the dots are three bars with the same middle at 2.3001 grams. The first reaches 0.0018 to each side, the second "
            "0.0009 and the third 0.0029.")
def opening(c):
    f = ph.Frame(c, (2.2960, 2.3040), (0, 10))
    ticks = [2.297, 2.298, 2.299, 2.300, 2.301, 2.302, 2.303]
    ruler(c, f, ticks, [f"{t:.3f}" for t in ticks])
    c.path([f(M, 0), f(M, 9.3)], color="muted", width=0.6, dash="dashed")
    for x in FOUR:
        c.point(f(x, 8.2), color=READ, r=2.8)
    c.text(f(2.30235, 8.2), "four weighings", pos="right", gap=0, color=READ)
    for k, (y, half, colour) in enumerate(((6.1, S, SPREAD), (4.0, U, MEAN), (1.9, T95[3] * U, RANGE)), 1):
        c.segment(tuple(f(M - half, y)), tuple(f(M + half, y)), color=colour, width=1.8)
        for e in (-half, half):
            c.segment(tuple(f(M + e, y - 0.45)), tuple(f(M + e, y + 0.45)), color=colour, width=1.2)
        c.point(f(M, y), color=colour, r=2.4)
        c.text(f(2.2960, y), f"report {k}", pos="right", gap=0, color=colour)
        c.text(f(2.3040, y), f"± {half:.4f} g", pos="left", gap=0, color=colour)
    c.text(f(2.3040, -1.9), "mass of the gas, in grams", pos="left", gap=0)
