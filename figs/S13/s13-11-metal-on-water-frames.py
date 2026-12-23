"""S13, Chapter 11, fig:fam-metal-on-water-frames. Three metals on water: two drawings and one photograph."""

import math

from _s13 import page
from _s13_11 import cup

from chb.figlib import FULL, figure, photo

WATER = "#E0F2FE"


@figure("s13-11-metal-on-water-frames", size=(FULL, 2.95), kind="photograph",
        alt="Three metals on water in a row. In a drawing lithium keeps its corners and gives off small bubbles. In a second drawing sodium has melted to a round ball that "
            "runs about. In a photograph potassium burns with a lilac flame on water that an indicator has turned violet.")
def frames(c):
    page(c, FULL, 2.95)
    for x, name, words in ((2.1, "lithium", "fizzes and floats"), (6.6, "sodium", "melts to a ball"), (11.2, "potassium", "a lilac flame")):
        c.text((x, 7.05), name, pos="center")
        c.text((x, 6.55), words, pos="center", size="footnotesize", color="mutedtext")
    for x in (2.1, 6.6):
        cup(c, x, 1.3, w=3.4, h=3.6, level=0.7, colour=WATER)
        c.text((x, 0.85), "a drawing", pos="center", size="footnotesize", color="mutedtext")
    y = 1.3 + 0.7 * 3.6
    c.path([(1.7, y - 0.12), (2.5, y - 0.16), (2.55, y + 0.3), (1.75, y + 0.34)], closed=True, color="ink", width=1.0, fill="#D1D5DB")
    for u, v, r in ((1.45, 0.25, 0.09), (1.3, 0.55, 0.12), (2.8, 0.3, 0.1), (2.95, 0.65, 0.12), (1.9, 0.65, 0.1), (2.3, 0.85, 0.12)):
        c.circle((u, y + v), r, color="ink", width=0.6, fill="white")
    pts = [(5.3 + 1.4 * t / 30, y + 0.09 * math.sin(t / 2.2)) for t in range(31)]
    c.path(pts, color="muted", width=1.0)
    c.circle((7.05, y + 0.16), 0.29, color="ink", width=1.0, fill="#D1D5DB")
    c.arrow((7.45, y + 0.35), (8.1, y + 0.35), color="ink", width=1.0)
    for u, v, r in ((6.6, 0.5, 0.1), (6.95, 0.75, 0.12), (7.3, 0.95, 0.1)):
        c.circle((u, y + v), r, color="ink", width=0.6, fill="white")
    photo.show(c, photo.read("photos/potassium-water"), 4.0, at=(9.2, 6.2), credit=False)
