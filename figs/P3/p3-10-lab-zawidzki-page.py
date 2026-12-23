"""P3, Chapter 10, fig:mix-lab-zawidzki-page. Empty paper with Raoult's lines for carbon disulfide and acetone."""

from _p3 import page
from _p3_10 import FIRST, SECOND, pl, tick_list

from chb.figlib import FULL, figure

H = 3.5


@figure("p3-10-lab-zawidzki-page", size=(FULL, H), kind="graph",
        alt="Squared paper: pressure from 0 to 700 millimetres of mercury against the mole fraction of carbon disulfide from 0 to 1. Three "
            "dashed lines of Raoult's law: carbon disulfide from 0 to 512, acetone from 344 to 0, and the total from 344 to 512. There "
            "are no dots.")
def lab_page(c):
    page(c, FULL, H)
    f = pl.Frame(c, (0, 1), (0, 700), box=(1.2, 0.8, 10.4, 7.8))
    for x in tick_list(0, 1, 0.05):
        c.segment(f(x, 0), f(x, 700), color="light", width=0.3)
    for y in tick_list(0, 700, 50):
        c.segment(f(0, y), f(1, y), color="light", width=0.3)
    f.axes(r"x_{\mathrm{A}}", "p", "", "mmHg", xticks=tick_list(0, 1, 0.2), xticklabels=("0", "0.2", "0.4", "0.6", "0.8", "1"), yticks=range(0, 701, 100))
    for a, b, colour in ((0, 512.3, FIRST), (343.8, 0, SECOND), (343.8, 512.3, "ink")):
        c.segment(f(0, a), f(1, b), color=colour, width=0.9, dash="dashed")
    c.text(f(1, 512) + (0.12, 0.0), "512.3, pure A", pos="right", color=FIRST)
    c.text(f(0, 343.8) + (0.15, 0.5), "343.8, pure B", pos="above right", color=SECOND)
    c.text(f(0.62, 448) + (0, 0.12), "total", pos="above left")
    c.text(f(0.6, 307) + (0.12, -0.05), "part of A", pos="below right", color=FIRST)
    c.text(f(0.75, 86) + (0.05, 0.05), "part of B", pos="above right", color=SECOND)
