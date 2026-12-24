"""F7, Chapter 5, fig:mtx-lab-grid. The squared paper of the lab with the first triangle."""

from _f7 import page
from _f7_05 import DARK, PAPER

from chb.figlib import WIDE, figure

CORNERS = {"P": (1, 1), "Q": (5, 1), "R": (1, 3)}


@figure("f7-05-lab-grid-sheet", size=(WIDE, 3.5), kind="graph",
        alt="Squared paper with two axes that go from minus 7 to 7 in steps of 1. A triangle has the corners P at 1, 1, Q at 5, 1 and R at 1, 3.")
def sheet(c):
    page(c, WIDE, 3.5)
    s, at = 0.56, (5.3, 4.4)

    def spot(x, y):
        return at[0] + s * x, at[1] + s * y

    for k in range(-7, 8):
        c.segment(spot(k, -7), spot(k, 7), color="light", width=0.6)
        c.segment(spot(-7, k), spot(7, k), color="light", width=0.6)
    c.arrow(spot(-7.2, 0), spot(7.6, 0), color=DARK, width=1.1)
    c.arrow(spot(0, -7.2), spot(0, 7.5), color=DARK, width=1.1)
    c.label(spot(7.95, 0), "x", pos="center")
    c.label(spot(0.5, 7.4), "y", pos="center")
    for k in range(-6, 7, 2):
        if k:
            c.label(spot(k, -0.55), str(k), pos="center", size="small", color="mutedtext")
            c.label(spot(-0.5, k), str(k), pos="center", size="small", color="mutedtext")
    c.path([spot(*p) for p in CORNERS.values()], closed=True, color=DARK, fill=PAPER, width=1.8)
    for word, p, d in (("P", CORNERS["P"], (-0.4, -0.35)), ("Q", CORNERS["Q"], (0.4, 0.25)), ("R", CORNERS["R"], (0.35, 0.4))):
        c.text(spot(p[0] + d[0], p[1] + d[1]), word)
