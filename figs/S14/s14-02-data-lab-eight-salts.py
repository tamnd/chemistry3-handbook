"""S14, Chapter 2, fig:giv-data-lab-eight-salts. Empty axes in two parts for the graph of the data lab."""

from _s14_02 import STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("s14-02-data-lab-eight-salts", size=(FULL, 2.6), kind="graph",
        alt="Empty axes in two parts, with a grid. To the right the pull number, from 0.8 to 1.3 and, after a gap, from 4.6 to 5.4. Upward the melting point from 0 to 3000 degrees C.")
def data_lab_eight_salts(c):
    page(c, FULL, 2.6)
    ticks = (0, 500, 1000, 1500, 2000, 2500, 3000)
    f = ph.Frame(c, (0.8, 1.3), (0, 3000), box=(1.4, 1.0, 7.4, 5.8))
    g = ph.Frame(c, (4.6, 5.4), (0, 3000), box=(8.2, 1.0, 12.7, 5.8))
    f.axes("", "", xticks=(0.8, 0.9, 1.0, 1.1, 1.2, 1.3), yticks=ticks, over=(0.0, 0.2))
    for t in ticks:
        c.segment(g(4.6, t), g(5.4, t), color="light", width=0.5)
    c.path([g(4.6, 0), (13.1, 1.0)], color="ink", width=0.9, arrow="->")
    for k in range(5):
        t = 4.6 + 0.2 * k
        c.segment(g(t, 0), g(t, 3000), color="light", width=0.5)
        c.label(g(t, 0), f"{t:.1f}", pos="below", size="footnotesize", gap=2.6, tick=True)
    for x in (7.7, 7.9):
        c.segment((x - 0.07, 0.82), (x + 0.07, 1.18), color="ink", width=1.0)
    c.text((6.9, 0.22), STRUT + "pull number")
    c.text((1.5, 6.22), STRUT + "melting point, in °C", pos="right", gap=0)
