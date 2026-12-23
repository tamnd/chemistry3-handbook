"""P3, Chapter 2, fig:acc-sand-graph. The largest possible rise of the sand, and the simulated readings with their doubt."""

from math import sqrt

from _p3 import GREY, STRUT, tint
from _p3_02 import HOT, SAND

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

MOST = 100 * 9.81 * 0.475 / 742              # K for 100 turns of 47.5 cm, quartz with 742 J/(kg K)
DOUBT = 0.1 * sqrt(2 / 12)                   # two readings with steps of 0.1 degrees
assert round(MOST, 2) == 0.63 and round(DOUBT, 2) == 0.04
assert round(100 * 0.5 / round(MOST, 2)) == 79 and round(100 * 0.8 / 1.26) == 63


@figure("p3-02-sand-after-turns", size=(FULL, 2.4), kind="graph", aspect="auto",
        alt="The rise of the temperature against the number of turns. A straight line shows the largest possible rise: 0.63 kelvin after 100 turns and 1.26 after 200. The simulated points lie below it, at 0.5 and 0.8. "
            "Two grey bars show the range of the simulation: 0.35 to 0.55 after 100 turns, and 0.6 to 1.0 after 200.")
def sand(c):
    ph.plot_frame(c, 0, 290, 0, 1.4, x=r"\mathrm{turns}", y=r"\Delta T", yunit="K", xticks=(0, 50, 100, 150, 200), yticks=(0, 0.5, 1.0), yticklabels=("0", "0.5", "1.0"))
    c.segment((0, 0), (210, 2.1 * MOST), color=SAND, width=1.8)
    for n, low, high, dt in ((100, 0.35, 0.55, 0.5), (200, 0.6, 1.0, 0.8)):
        c.polygon([(n - 5, low), (n + 5, low), (n + 5, high), (n - 5, high)], fill=tint(GREY, 0.65), color=None)
        c.segment((n, dt - DOUBT), (n, dt + DOUBT), color=HOT, width=1.6, layer=3)
        c.points([(n, dt)], color=HOT, r=3.0)
    c.points([(0, 0)], color=HOT, r=3.0)
    c.text((214, 1.30), STRUT + "nothing is lost", pos="right", gap=0, color=SAND)
    c.text((210, 0.86), STRUT + "one simulation", pos="right", gap=0, color=HOT)
    c.text((210, 0.66), STRUT + "other losses", pos="right", gap=0, color="mutedtext")
