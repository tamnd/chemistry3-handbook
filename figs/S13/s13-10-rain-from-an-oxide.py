"""S13, Chapter 10, fig:tre-rain-from-an-oxide. From sulfur in coal to rain with an acid in it."""

import math

from _s13 import page
from _s13_10 import CLOUD, heap

from chb.figlib import FULL, figure, tint

SO2 = [("O", -1.35, -0.75), ("O", 1.35, -0.75), ("S", 0, 0)]


def cloud(c, x, y, s, colour):
    for dx, dy, r in ((-0.9, 0, 0.5), (-0.3, 0.3, 0.62), (0.45, 0.25, 0.6), (1.0, -0.05, 0.45), (0.1, -0.15, 0.55)):
        c.circle((x + dx * s, y + dy * s), r * s, color=None, fill=colour)


@figure("s13-10-rain-from-an-oxide", size=(FULL, 2.45), kind="drawing",
        alt="A chimney gives off gas with sulfur dioxide, SO2. The gas goes into the air and meets water and oxygen in a cloud. Rain falls from the "
            "cloud into a lake, and beside the rain stands: H2SO3 and H2SO4.")
def rain(c):
    page(c, FULL, 2.45)
    c.polygon([(0.5, 0.7), (3.1, 0.7), (3.1, 1.9), (0.5, 1.9)], fill=tint("#475569", 0.6), color="ink", width=0.7)
    c.polygon([(1.9, 1.9), (2.7, 1.9), (2.55, 3.7), (2.05, 3.7)], fill=tint("#475569", 0.4), color="ink", width=0.7)
    c.text((1.6, 0.3), "coal burns", pos="center")
    for x, y in ((2.9, 4.4), (4.3, 5.2), (5.3, 4.5)):
        heap(c, x, y, SO2, r=0.2)
    c.label((4.1, 4.35), r"\mathrm{SO_2}", pos="center")
    c.arrow((5.95, 4.85), (7.1, 4.85), width=1.1)
    cloud(c, 9.1, 4.7, 1.35, tint(CLOUD, 0.4))
    c.text((9.15, 4.75), "water, oxygen", pos="center")
    for i in range(9):
        x = 7.9 + 0.3 * i
        y = 3.45 - 0.35 * (i % 3)
        c.segment((x, y), (x - 0.12, y - 0.45), color="#2F5D9B", width=0.9)
    c.path([(7.2 + 0.2 * i, 1.05 + 0.05 * math.sin(1.7 * i)) for i in range(20)] + [(10.6, 0.55), (7.7, 0.55)], closed=True, color=None,
           fill=tint("#2F5D9B", 0.55))
    c.text((9.1, 0.3), "lake", pos="center")
    c.label((11.0, 2.9), r"\mathrm{H_2SO_3}", pos="right")
    c.label((11.0, 2.3), r"\mathrm{H_2SO_4}", pos="right")
