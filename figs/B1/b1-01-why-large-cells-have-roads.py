"""B1, Chapter 1, fig:cel-roads. The longest way in a bacterium and in a nerve cell, by chance and with a carrier. Not to one scale."""

import numpy as np
from _b1 import STRUT, page
from _b1_01 import crossing, rod

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

DAY = 86400.0
assert abs(crossing(1) - 0.017) < 0.001 and abs(crossing(1e6) / DAY / 365.25 / 530 - 1) < 0.01 and round(1e6 / DAY) == 12


@figure("b1-01-why-large-cells-have-roads", size=(FULL, 2.35), kind="drawing",
        alt="Two cells. Above, a bacterium, 1 µm wide, with a crooked path of chance across it: 0.017 seconds by chance, 1 second carried. Below, a nerve cell with a round body and a fibre of 1 metre, drawn with a gap in it. A straight road runs through the fibre with a small carrier and its load: 530 years by chance, 12 days carried.")
def f(c):
    page(c, FULL, 2.35)
    x, y, wide = 2.1, 4.55, 1.8
    rod(c, x, y, 3.6, wide, "#EEF5FB", "ink", width=1.2)
    rng = np.random.default_rng(12)
    t = np.linspace(-1, 1, 26)                        # a crooked way from the lower to the upper side: a sketch, not a simulated walk
    way = [(x + 0.35 * rng.normal(), y + 0.72 * a + 0.10 * rng.normal()) for a in t]
    way[0], way[-1] = (x - 0.1, y - 0.76), (x + 0.2, y + 0.76)
    c.path(way, color="series1", width=0.9)
    for p in (way[0], way[-1]):
        c.circle(p, 0.09, fill="series1", color=None)
    c.arrow((x + 2.05, y - wide / 2), (x + 2.05, y + wide / 2), both=True)
    c.text((x + 2.2, y), STRUT + "1 µm", pos="right", gap=0)
    body, low = (1.35, 1.75), 0.32
    arms = [(-150, 0.55), (165, 0.6), (120, 0.62), (75, 0.6), (-105, 0.55), (-60, 0.5)]
    for a, reach in arms:                             # the short arms of the body
        u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        n = np.array([-u[1], u[0]])
        p = np.array(body)
        c.polygon([p + 0.7 * u + 0.16 * n, p + (0.75 + reach) * u, p + 0.7 * u - 0.16 * n], fill="#EEF5FB", color="ink", width=0.9, layer=FILL)
    c.circle(body, 0.78, fill="#EEF5FB", color="ink", width=1.2)
    c.circle(body, 0.26, fill="#C3CAD2", color="ink", width=0.8)
    for a, b in ((2.02, 4.35), (4.65, 7.45)):         # the fibre in two pieces, with a gap that stands for the long rest
        c.polygon([(a, body[1] - low / 2), (b, body[1] - low / 2), (b, body[1] + low / 2), (a, body[1] + low / 2)], fill="#EEF5FB", color=None)
        for s in (-1, 1):
            c.segment((a, body[1] + s * low / 2), (b, body[1] + s * low / 2), width=1.1)
        c.segment((a, body[1]), (b, body[1]), color="series2", width=1.4)
    for g in (4.35, 4.65):
        c.segment((g - 0.1, body[1] - 0.32), (g + 0.1, body[1] + 0.32), width=0.9)
    for s in (0.25, 0.0, -0.25):
        c.segment((7.45, body[1] + 0.1 * s), (7.85, body[1] + 1.2 * s), width=1.1)
        c.circle((7.88, body[1] + 1.2 * s), 0.07, fill="ink", color=None)
    c.circle((3.1, body[1] + 0.3), 0.17, fill="series2", color=None)
    c.segment((3.1, body[1] + 0.13), (3.1, body[1]), color="series2", width=1.2)
    c.arrow((3.35, body[1] + 0.38), (4.0, body[1] + 0.38), color="series2")
    c.arrow((2.05, 0.65), (7.9, 0.65), both=True)
    c.text((5.0, 0.65), STRUT + "1 m", pos="below", gap=2)
    c.text((8.7, 5.6), STRUT + "by chance", pos="right", color="series1", gap=0)
    c.text((11.1, 5.6), STRUT + "carried", pos="right", color="series2", gap=0)
    c.segment((8.6, 5.3), (13.4, 5.3), color="light", width=0.8)
    for z, a, b in ((y - 0.05, "0.017 s", "1 s"), (body[1], "530 years", "12 days")):
        c.text((8.7, z), STRUT + a, pos="right", gap=0)
        c.text((11.1, z), STRUT + b, pos="right", gap=0)
