"""T1, Chapter 6, Section 4, for the check. A desert at noon and a field with fog in winter."""

import math

from _t1 import page
from _t1_06 import GREY, METAL, panel, tint, words

from chb.figlib import FULL, figure

H = 2.6


@figure("t1-06-check-which-is-wetter", size=(FULL, H), kind="drawing",
        alt="Left: a desert under a high sun, with dunes and a cactus, 35 degrees Celsius and 20 percent. Right: a bare tree on a field in the fog, 0 degrees and 100 percent.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.2, 1.3, 6.55, 6.4, colour="#F59F00", share=0.88)
    panel(c, 6.9, 1.3, 13.25, 6.4)
    c.circle((5.2, 5.4), 0.45, color="#D9480F", width=1.2, fill=tint("#F59F00", 0.3))
    for a in range(0, 360, 45):
        u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
        c.segment((5.2 + 0.58 * u, 5.4 + 0.58 * v), (5.2 + 0.8 * u, 5.4 + 0.8 * v), color="#D9480F", width=1.2)
    dune = [(0.3 + 6.15 * k / 60, 2.5 + 0.45 * math.sin(2.2 * math.pi * k / 60) + 0.2 * math.sin(5 * math.pi * k / 60)) for k in range(61)]
    c.path([(0.3, 1.45), *dune, (6.45, 1.45)], closed=True, color="#8A6D3B", width=1.0, fill=tint("#8A6D3B", 0.55))
    for pts in ([(3.0, 2.2), (3.0, 4.4)], [(3.0, 3.1), (2.4, 3.1), (2.4, 3.8)], [(3.0, 2.8), (3.6, 2.8), (3.6, 3.6)]):
        c.path(pts, color="#4D7C0F", width=5.5)
    c.path([(7.0, 2.3), (13.15, 2.3), (13.15, 1.45), (7.0, 1.45)], closed=True, color=None, fill=tint("#4D7C0F", 0.75))
    c.segment((7.0, 2.3), (13.15, 2.3), color="#4D7C0F", width=1.0)
    c.segment((9.1, 2.3), (9.1, 3.9), color="#6B3F1D", width=3.5)
    for u, v in ((-0.9, 5.0), (-0.4, 5.6), (0.3, 5.7), (0.95, 5.1)):
        c.segment((9.1, 3.7), (9.1 + u, v), color="#6B3F1D", width=1.8)
        c.segment((9.1 + 0.6 * u, 3.7 + 0.6 * (v - 3.7)), (9.1 + 0.6 * u + 0.35 * (1 if u > 0 else -1), 5.0), color="#6B3F1D", width=1.0)
    for k, y in enumerate((2.75, 3.2, 3.7, 4.2, 4.7)):
        x = 7.5 + 0.45 * (k % 3)
        c.path([(x + 0.1 * i, y + 0.06 * math.sin(0.9 * i)) for i in range(46)], color=METAL if k % 2 else GREY, width=2.2, opacity=0.55)
    words(c, 3.37, 0.75, "35 °C, 20 \\%")
    words(c, 10.07, 0.75, "0 °C, 100 \\%")
