"""A3, Chapter 11: lab two buffers."""

from _a3_11 import GREY, Graph, page, tint
from chb.figlib import FULL, figure


@figure("a3-11-lab-two-buffers", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="An empty graph with squares: voltage from minus 120 to 260 millivolts against pH from 2 to 10. Nothing is drawn in it.")
def lab_two_buffers(c):
    page(c, FULL, 3.4)
    g = Graph(c, (2, 10), (-120, 260), (1.6, 1.3, 11.4, 6.5), [2, 3, 4, 5, 6, 7, 8, 9, 10], [-100, -50, 0, 50, 100, 150, 200, 250], "pH", "voltage, mV")
    for k in range(17):
        c.segment(g(2 + k / 2, -120), g(2 + k / 2, 260), color=tint(GREY, 0.7 if k % 2 else 0.45), width=0.5, layer=0)
    for v in range(-120, 261, 10):
        c.segment(g(2, v), g(10, v), color=tint(GREY, 0.45 if v % 50 == 0 else 0.75), width=0.5, layer=0)
