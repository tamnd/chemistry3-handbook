"""T2, Chapter 12, fig:mbr-sweep-the-wall. A gap between two membranes without and with a net."""

import math

from _t2 import BACK, GREY, MAIN, MARK, WATER, hatch, page, tint, words
from _t2_01 import rect
from _t2_12 import SALT, fluid

from chb.figlib import FULL, figure


@figure("t2-12-sweep-the-wall", size=(FULL, 2.7), kind="drawing",
        alt="Two gaps between two membranes. In the left one the stream runs straight and a thick film lies on each wall. In the "
            "right one round threads touch the walls in turn, the stream winds between them and the film is thin.")
def views(c):
    page(c, FULL, 2.7)
    for x in (0.6, 7.2):
        fluid(c, x, 1.7, x + 5.7, 5.3, 0.88)
        hatch(c, x, 1.4, x + 5.7, 1.7, step=0.18)
        hatch(c, x, 5.3, x + 5.7, 5.6, step=0.18)
    for a, b in ((1.7, 2.5), (4.5, 5.3)):
        rect(c, 0.6, a, 6.3, b, colour=None, fill=SALT, k=0.72, width=0, layer=BACK)
    for a, b in ((1.7, 1.95), (5.05, 5.3)):
        rect(c, 7.2, a, 12.9, b, colour=None, fill=SALT, k=0.72, width=0, layer=BACK)
    for y in (2.95, 3.5, 4.05):
        c.arrow((0.8, y), (6.1, y), color=WATER, width=1.3)
    for i, x in enumerate((8.3, 10.05, 11.8)):
        c.circle((x, 2.5 if i % 2 else 4.5), 0.78, fill=tint(GREY, 0.6), color=GREY, width=1.0, layer=MAIN)
    for s in (-0.22, 0.22):
        c.path([(7.3 + 0.056 * i, 3.5 + s - 0.95 * math.sin((7.3 + 0.056 * i - 7.425) / 1.75 * math.pi)) for i in range(100)], color=WATER, width=1.3, arrow="->", layer=MARK)
    words(c, 3.45, 6.1, "an empty gap")
    words(c, 10.05, 6.1, "a net of threads")
    words(c, 3.45, 0.95, "a thick film full of salt", colour=SALT)
    words(c, 10.05, 0.95, "a thin film", colour=SALT)
