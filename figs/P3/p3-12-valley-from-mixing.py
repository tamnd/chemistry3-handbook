"""P3, Chapter 12, fig:ext-valley-from-mixing. A straight line and the mixing curve make a valley."""

from _p3_12 import GIBBS, GREY, STOCK, bottom, dot, minus, page, ph, valley, words

from chb.figlib import FULL, figure

COLOURS = "real"
TILT = 2.0
X = bottom(TILT)
assert round(X, 2) == 0.31 and round(valley(X, TILT), 2) == -0.91 and round(valley(0.5, 0), 2) == -1.72


@figure("p3-12-valley-from-mixing", size=(FULL, 3.1), kind="graph",
        alt="Three curves over the share of B from 0 to 1. A straight line climbs from 0 to 2 kJ. The mixing curve hangs from 0 to 0 "
            "with its lowest point at minus 1.72 in the middle. Their sum starts at 0, falls to minus 0.91 at a share of 0.31, and ends at 2.")
def from_mixing(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (0, 1), (-2, 2.2), box=(1.3, 0.9, 9.8, 7.0))
    f.axes("x", "G_\\mathrm{sys}", "", "kJ", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(-2, -1, 0, 1, 2))
    c.segment(f(0, 0), f(1, 0), width=0.7)
    f.curve(lambda x: x * TILT, 0, 1, color=STOCK, width=1.1)
    f.curve(lambda x: valley(x, 0), 0, 1, color=GREY, width=1.1, n=400)
    f.curve(lambda x: valley(x, TILT), 0, 1, color=GIBBS, width=2.2, n=400)
    dot(c, f(X, valley(X, TILT)), r=0.11)
    c.segment(f(X, valley(X, TILT)), f(X, -2), color="muted", width=0.7, dash="dashed")
    words(c, f(X, -1.86), "0.31", pos="right", gap=3)
    words(c, f(0.33, 1.2), "two boxes: a line", color=STOCK)
    words(c, f(0.6, -1.28), "mixing: a rope", color="mutedtext")
    words(c, f(0.67, 0.28), "the sum", color=GIBBS)
    c.arrow(f(1.05, 0), f(1.05, TILT), color=STOCK, width=1.1)
    c.text(f(1.06, 1), f"$\\Delta G^\\circ = {minus(TILT, 1)}$", pos="right", color=STOCK, gap=2)
