"""T2, Chapter 11, fig:scd-problem-towels. The ten invented readings of exr:scd-read-the-bend."""

from _t2 import WATER, page, says
from _t2_01 import graph
from _t2_11 import TOWELS, dot
from chb.figlib import figure


@figure("t2-11-problem-towels", size=((4.77), 2.8), kind="graph",
        alt="Ten open rings that fall in a straight row for three hours, then bend, and lie nearly flat after eight hours.")
def views(c):
    page(c, (4.77), 2.8)
    g = graph(c, (1.5, 1.4, 11.2, 5.9), (0, 15.5), (0, 8.6), [0, 2, 4, 6, 8, 10, 12, 14], [0, 2, 4, 6, 8], "time in h", "water in the cloth, in kg")
    for t, m in TOWELS:
        dot(c, g(t, m), WATER, r=0.1, ring=True)
    says(c, 11.9, 0.3, "invented")
