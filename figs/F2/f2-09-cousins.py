"""F2, Chapter 9, fig:tlc-cousins. Paper, plate, column and gas: one idea in four tools."""

import math

from _f2_09 import BLUE, EDGE, WATER, YELLOW, page, spot, strip, tint
from _f2_09_plate import plate

from chb.figlib import FULL, figure

NAMES = (("paper", "stands: paper", "flows: water", "here"), ("plate", "stands: silica", "flows: a liquid", "here"), ("column", "stands: silica", "flows: a liquid", "A4"), ("gas", "stands: a film", "flows: a gas", "F1 and A4"))


@figure("f2-09-cousins", size=(FULL, 3.0), kind="map",
        alt="Four tools side by side. A strip of paper with two spots. A plate with two spots. A glass column with silica and two bands, from which drops fall. A long coiled tube with a graph of two peaks. Under each: what stands, what flows, and where the series teaches it.")
def cousins(c):
    page(c, FULL, 3.0)
    mid = [1.75 + 3.33 * i for i in range(4)]
    strip(c, (mid[0] - 0.55, 2.55), 0.055, w=20, h=84, start=14, front=56, spots=[(10, 14, YELLOW), (10, 38, BLUE)])
    plate(c, (mid[1] - 0.93, 2.55), 0.062, w=30, front=54, spots=[(15, 14), (15, 38)])
    x, y = mid[2], 2.95
    c.path([(x - 0.42, y + 0.5), (x + 0.42, y + 0.5), (x + 0.42, y + 3.2), (x - 0.42, y + 3.2)], closed=True, fill="#F3F0E8", color=None)
    c.path([(x - 0.42, y + 3.2), (x + 0.42, y + 3.2), (x + 0.42, y + 3.8), (x - 0.42, y + 3.8)], closed=True, fill=tint(WATER, 0.75), color=None)
    for v, colour in ((2.45, YELLOW), (1.15, BLUE)):
        c.path([(x - 0.41, y + v), (x + 0.41, y + v), (x + 0.41, y + v + 0.32), (x - 0.41, y + v + 0.32)], closed=True, fill=tint(colour, 0.3), color=None)
    c.path([(x - 0.42, y + 4.2), (x - 0.42, y + 0.5), (x - 0.09, y + 0.2), (x - 0.09, y - 0.1)], width=1.2)
    c.path([(x + 0.42, y + 4.2), (x + 0.42, y + 0.5), (x + 0.09, y + 0.2), (x + 0.09, y - 0.1)], width=1.2)
    spot(c, (x, y - 0.32), WATER, 0.07, 0.1, layers=1)
    x = mid[3]
    for i in range(4):
        n = 40
        c.path([(x + 1.0 * math.cos(2 * math.pi * j / n), 5.55 + 0.27 * i + 0.3 * math.sin(2 * math.pi * j / n)) for j in range(n)], closed=True, color=EDGE, width=1.5)
    c.path([(x - 1.2, 4.6), (x - 1.2, 2.75), (x + 1.25, 2.75)], width=0.9)
    pts = [(x - 1.2 + 2.4 * j / 120, 2.85 + 1.5 * math.exp(-((j - 40) / 4.5) ** 2) + 0.95 * math.exp(-((j - 82) / 8) ** 2)) for j in range(121)]
    c.path(pts, color="accent", width=1.3)
    for i, (name, a, b, where) in enumerate(NAMES):
        c.text((mid[i], 1.95), r"\strut " + name, gap=0)
        c.text((mid[i], 1.42), r"\strut " + a, gap=0, size="footnotesize")
        c.text((mid[i], 0.98), r"\strut " + b, gap=0, size="footnotesize")
        c.text((mid[i], 0.35), r"\strut " + (where if where == "here" else f"taught in {where}"), gap=0, size="footnotesize", color="mutedtext")
        if i:
            c.segment((mid[i] - 1.665, 0.3), (mid[i] - 1.665, 7.3), color="light", width=0.8)
