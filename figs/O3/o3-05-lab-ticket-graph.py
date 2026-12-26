"""O3, Chapter 5, fig:hid-lab-ticket-graph. Invented counts with a curve, and an empty graph."""

from _o3 import IN, STRUT
from _o3_05 import dots, graph, page

from chb.figlib import FULL, figure


@figure("o3-05-lab-ticket-graph", size=(FULL, 2.35), kind="graph",
        alt="Two graphs with the same axes: beans on the tray from 0 to 80, and beans picked in 30 seconds from 0 to 30. The left one has six invented points and a bent curve. The right one is empty.")
def views(c):
    page(c, FULL, 2.35)
    for k, title in enumerate(("invented", "yours")):
        x0 = 1.0 + 6.75 * k
        f = graph(c, (x0, 1.35, x0 + 5.1, 4.75), (0, 80), (0, 35), "beans on the tray", "picked in 30 s", (0, 20, 40, 60, 80), (0, 10, 20, 30))
        c.text((x0 + 5.1, 5.2), STRUT + title, pos="left", gap=0, color="mutedtext")
        if k == 0:
            f.curve(lambda d: 30 * d / (15 + d), 0, 80, color=IN, width=1.4)
            dots(c, f, (3, 6, 12, 25, 50, 80), (5, 8, 14, 18, 24, 25))
