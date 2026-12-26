"""B2, Chapter 10, fig:rsp-lab-shares. An empty graph for the table of the lab."""

from _b2_10 import Plot, lines, oxygen, page
from chb.figlib import FULL, figure

H = 2.8


@figure("b2-10-lab-shares", size=(FULL, H), kind="graph",
        alt="An empty graph. The upright scale is the loaded share from 0 to 100 percent. Four upright lines stand for the four states: no oxygen, "
            "just after a little oxygen, a little later, and a steady run with much oxygen.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.4, 1.75, 13.1, 6.1), (0, 4), (0, 100))
    p.axes((), range(0, 101, 20), "", r"loaded share, \%", grid=True)
    for k, w in enumerate((("no oxygen",), ("just after a", "little oxygen"), ("a little later",), ("steady run with", "much oxygen"))):
        p.upright(k + 0.5, 0, 100)
        lines(c, p.u(k + 0.5), 1.35, w)
