"""F7, Chapter 7, fig:apt-prism. A prism for light, and a formula for a list of characters."""

import numpy as np
from _f7_07 import AMMONIA, DARK, PAPER, apart, page, row, square, three

from chb.figlib import FULL, figure

RAYS = ("#B91C1C", "#D97706", "#CA8A04", "#15803D", "#1D4ED8", "#6D28D9")


@figure("f7-07-prism-for-a-list", size=(FULL, 1.8), kind="drawing",
        alt="At the left a white ray goes into a glass prism, and six coloured rays leave it. At the right the list 12, 0, 2 goes into a box with a sum sign, and three rows leave it: three times A1, once A2 and four times E.")
def prism(c):
    page(c, FULL, 1.8)
    c.path([(-0.1, -0.1), (6.55, -0.1), (6.55, 4.67), (-0.1, 4.67)], closed=True, color=None, fill="#334155")
    a, b, d = np.array((1.9, 1.3)), np.array((4.5, 1.3)), np.array((3.2, 3.75))
    enter, leave = a + 0.5 * (d - a), d + 0.52 * (b - d)
    c.path([(0.0, 1.75), tuple(enter)], color="white", width=2.6)
    for k, color in enumerate(RAYS):
        q = leave + (k - 2.5) * 0.045 * (b - d)
        c.path([tuple(enter), tuple(q)], color=color, width=0.9, opacity=0.8)
        c.path([tuple(q), (6.5, 1.95 - 0.27 * k)], color=color, width=2.6)
    c.path([tuple(p) for p in (a, b, d)], closed=True, color="white", fill="#BFD7EA", width=1.2, opacity=0.35)
    c.path([tuple(p) for p in (a, b, d)], closed=True, color="white", width=1.2)
    c.text((1.0, 0.75), "white light", color="white", size="small")
    c.text((5.35, 0.2), "colors", color="white", size="small")
    three(c, 6.95, 3.2, (12, 0, 2), cell=(0.62, 0.7), heads=False)
    c.arrow((8.85, 2.85), (9.4, 2.85), color="muted", width=1.2)
    square(c, (9.5, 2.05), (10.9, 3.65), color=DARK, fill=PAPER, width=1.2)
    c.label((10.2, 2.85), r"\frac1h\sum", pos="center", size="large")
    for k, (n, r) in enumerate(zip(apart("C3v", (12, 0, 2)), AMMONIA, strict=True)):
        y = 4.15 - 1.3 * k
        c.arrow((11.0, 2.85 + 0.25 * (1 - k)), (11.9, y), color="muted", width=1.2)
        c.label((12.0, y), (str(n) if n > 1 else "") + row(r), pos="right", gap=0, size="large")
    c.text((7.85, 0.75), "a list", size="small")
    c.text((12.2, 0.75), "its rows", size="small")
