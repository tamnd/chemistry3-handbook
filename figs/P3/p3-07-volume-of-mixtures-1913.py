"""P3, Chapter 7, fig:pot-volume-of-mixtures-1913. The volume of a mole of alcohol and water, and its sag."""

from _p3 import page
from _p3_07 import ALCOHOL, PURE_A, PURE_B, SAG, VM, WATER, X, minus

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
VOLUME = "#6D28D9"
LOW = int(SAG.argmin())


@figure("p3-07-volume-of-mixtures-1913", size=(FULL, 3.5), kind="graph",
        alt="Two panels over the mole fraction of alcohol. Above, 101 points rise from 18.05 cubic centimetres for one mole of "
            "water to 58.36 for alcohol and lie a little under a straight line. Below, the distance from the line: a hollow "
            "with its lowest point, minus 1.1, near the mole fraction 0.4.")
def volume(c):
    page(c, FULL, 3.5)
    top = ph.Frame(c, (0, 1), (10, 62), box=(1.2, 4.05, 11.3, 8.2))
    top.axes("", "", "", "", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1], yticks=[20, 40, 60], over=0.15)
    c.text(top(0, 62) + (0.12, 0.3), "$V_\\mathrm{m}$ in cm³/mol", pos="right", gap=2)
    c.path([top(0, PURE_A), top(1, PURE_B)], color="muted", width=0.9)
    for x, v in zip(X, VM, strict=True):
        c.circle(top(x, v), 0.035, color=VOLUME, width=0.4, fill=VOLUME)
    c.point(top(0, PURE_A), r=2.4, color=WATER)
    c.point(top(1, PURE_B), r=2.4, color=ALCOHOL)
    c.text(top(0.015, 13.2), "water, 18.05", pos="right", color=WATER, gap=3)
    c.text(top(0.985, 60), "alcohol, 58.36", pos="left", color=ALCOHOL, gap=6)
    low = ph.Frame(c, (0, 1), (-1.25, 0), box=(1.2, 0.85, 11.3, 3.05))
    low.axes(r"x_\mathrm{B}", "", "", "", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1], yticks=[-1, -0.5, 0], over=0.15)
    for x, v in zip(X, SAG, strict=True):
        c.circle(low(x, v), 0.035, color=VOLUME, width=0.4, fill=VOLUME)
    c.text(low(X[LOW], SAG[LOW]), f"{minus(SAG[LOW], 1)} at 0.4", pos="above", gap=9)
    c.text(low(0.72, -0.18), "the same, less the straight line", color="mutedtext")
