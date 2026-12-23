"""E1, Chapter 6, fig:pan-roots. A coating on smooth and on blasted metal, and how much a sticky tape took off (Guerrero-Vacas and others, 2023)."""

import random

from _e1 import page
from _e1_06 import STEEL, quad, tint

from chb.figlib import FILL, FULL, MARK, figure

COAT = "#3F4650"


@figure("e1-06-how-it-holds-the-pan", size=(FULL, 2.0), kind="drawing",
        alt="Left a dark coating lies on a smooth grey metal; its right part has come off and bends up. In the middle the same coating lies on metal with "
            "many small pits and fills them all. Right two bars show the area that came off in the test: 71 percent on the smooth metal, none on the "
            "blasted metal.")
def roots(c):
    page(c, FULL, 2.0)
    x0, x1, y = 0.1, 4.0, 2.2
    quad(c, x0, 0.95, x1, y, color=None, fill=tint(STEEL, 0.55), layer=FILL)
    low = [(2.2 + 1.7 * k / 12, y + 0.95 * (k / 12) ** 2) for k in range(13)]
    c.path([(x0, y), *low, *[(p[0] - 0.12 * k / 12, p[1] + 0.4) for k, p in reversed(list(enumerate(low)))], (x0, y + 0.4)], closed=True, color=None, fill=COAT, layer=FILL)
    c.segment((x0, y), (x1, y), color=STEEL, width=1.0, layer=MARK)
    x0, x1 = 4.7, 8.6
    rng = random.Random(3)
    n = 34
    edge = [(x0 + (x1 - x0) * k / n, y + (0.0 if k % 2 else -1) * rng.uniform(0.16, 0.42)) for k in range(n + 1)]
    c.path([(x0, 0.95), *edge, (x1, 0.95)], closed=True, color=None, fill=tint(STEEL, 0.55), layer=FILL)
    c.path([(x0, y + 0.4), *edge, (x1, y + 0.4)], closed=True, color=None, fill=COAT, layer=FILL)
    for x, a, b in ((2.05, "smooth metal", "the coating comes off"), (6.65, "blasted metal", "it holds in the pits")):
        c.text((x, 4.55), a, pos="center")
        c.text((x, 0.45), b, pos="center")
    c.text((11.3, 4.55), "came off with a sticky tape", pos="center")
    for yy, v, words in ((3.0, 71, "smooth"), (1.75, 0, "blasted")):
        if v:
            quad(c, 10.4, yy - 0.3, 10.4 + 2.0 * v / 100, yy + 0.3, color=COAT, width=0.7, fill=tint(COAT, 0.4), layer=FILL)
        c.segment((10.4, yy - 0.42), (10.4, yy + 0.42), color="ink", width=0.9)
        c.text((10.25, yy), words, pos="left", gap=0)
        c.text((10.5 + 2.0 * v / 100, yy), f"{v} percent", pos="right", gap=0)
    c.text((11.3, 0.9), "share of the area", pos="center")
