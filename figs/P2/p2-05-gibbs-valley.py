"""P2, Chapter 5, fig:far-gibbs-valley. The Gibbs energy of N2O4 and NO2 under a piston, with and without mixing."""

from _p2_05 import BACKWARD, BOTTOM, valley

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

DG = 4.73


@figure("p2-05-gibbs-valley", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The Gibbs energy in kilojoules, from minus 2 to 5, against the part that is split, from 0 to 1. A straight dashed "
            "line goes from 0 up to 4.73: the gases kept apart. The curve of the mixture starts and ends at the same two points, "
            "falls steeply from both, and has its lowest point of minus 0.95 at 0.19. Two arrows point down into the valley.")
def gibbs_valley(c):
    pl.plot_frame(c, 0, 1, -2, 5, x="\\alpha", y="", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(-2, -1, 0, 1, 2, 3, 4, 5))
    c.text((0, 5), "$G$ from the start, kJ", pos="above right", gap=8)
    c.segment((0, 0), (1, DG), color="muted", width=1.0, dash="dashed")
    xs = [i / 400 for i in range(401)]
    c.curve([(x, valley(DG, (1, 0), (-1, 2), x)) for x in xs], color="accent")
    low = valley(DG, (1, 0), (-1, 2), BOTTOM)
    c.segment((BOTTOM, -2), (BOTTOM, low), color="muted", width=0.7, dash="dashed")
    c.point((BOTTOM, low), r=3)
    for x in (0, 1):
        c.point((x, DG * x), r=2.4)
    c.text((BOTTOM + 0.012, -1.6), "0.19", pos="right", gap=0)
    c.text((0.44, 2.35), "kept apart", pos="above left", gap=2)
    c.text((0.74, 1.35), "mixed", pos="below right", gap=2, color="accent")
    c.arrow((0.03, -0.75), (0.13, -1.25), color="accent", width=1.4)
    c.arrow((0.50, -0.15), (0.33, -0.95), color=BACKWARD, width=1.4)
