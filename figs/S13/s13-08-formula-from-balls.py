"""S13, Chapter 8, fig:men-formula-from-balls. Six molecules of water are counted, and the count gives the formula."""

import math

from _s13 import page
from _s13_08 import ball, f

from chb.figlib import FULL, figure

O, H = "#BE123C", "#475569"
AT = [(0.95, 5.0, 20), (2.55, 5.3, 200), (4.15, 4.85, 80), (1.0, 2.9, 300), (2.6, 3.2, 130), (4.2, 2.75, 250)]


@figure("s13-08-formula-from-balls", size=(FULL, 2.5), kind="particles",
        alt="On the left six molecules of water, each a red ball with two small balls. In the middle the same balls in rows: six red ones, "
            "and under each red one two small ones. The counts are 6 oxygen and 12 hydrogen. On the right the formula H2O.")
def formula(c):
    page(c, FULL, 2.5)
    for x, y, a in AT:
        for d in (-52, 52):
            t = math.radians(a + d)
            ball(c, x + 0.44 * math.cos(t), y + 0.44 * math.sin(t), 0.23, H, 0.8)
        ball(c, x, y, 0.36, O, 0.45)
    c.text((2.55, 1.2), "6 molecules of water")
    c.arrow((5.05, 3.9), (5.65, 3.9), color="ink", width=1.4)
    for k in range(6):
        x = 6.3 + 0.78 * k
        ball(c, x, 4.9, 0.33, O, 0.45)
        for d in (-0.19, 0.19):
            ball(c, x + d, 3.35, 0.18, H, 0.8)
        c.segment((x, 4.45), (x, 3.65), color="light", width=0.9)
    c.text((8.25, 5.6), "6 oxygen atoms", color=O)
    c.text((8.25, 2.75), "12 hydrogen atoms", color=H)
    c.text((8.25, 1.2), "2 for each 1")
    c.arrow((10.85, 3.9), (11.45, 3.9), color="ink", width=1.4)
    c.label((12.4, 3.9), f("H2O"), pos="center", size="Large")
    c.text((12.4, 1.2), "formula")
