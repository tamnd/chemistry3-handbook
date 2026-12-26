"""A3, Chapter 14: angles of a crystal."""

import math

from _a3_14 import ANALYTE, Graph, page, words
from chb.figlib import FULL, figure


@figure("a3-14-angles-of-a-crystal", size=(FULL, 2.3), aspect="auto", kind="spectrum",
        alt="Six upright lines of equal height on an axis of twice the angle from 20 to 70 degrees, at 27.37, 31.70, 45.45, 53.87, "
            "56.47 and 66.23 degrees.")
def angles_of_a_crystal(c):
    page(c, FULL, 2.3)
    g = Graph(c, (20, 70), (0, 1), (0.9, 1.25, 11.8, 2.6), [20, 30, 40, 50, 60, 70], [], "twice the angle, degrees", "")
    for k, n in enumerate((3, 4, 8, 11, 12, 16)):
        a = 2 * math.degrees(math.asin(1.5406 * math.sqrt(n) / (2 * 5.640)))
        c.segment(g(a, 0), g(a, 1), color=ANALYTE, width=2.0)
        low = 0.75 if k == 4 else 0.3
        words(c, g(a, 1)[0], g(a, 1)[1] + low, f"{a:.2f}", ANALYTE)
    words(c, 0.9, 5.3, "table salt, places computed, all heights drawn equal", pos="right")
