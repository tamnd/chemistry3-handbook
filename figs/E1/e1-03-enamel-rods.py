"""E1, Chapter 3, fig:tee-rods. From the tooth to the rods and to the crystals, each with its scale bar. A drawing with the sizes of a review."""

import random

from _e1 import page, tint
from _e1_03 import ENAMEL, STRUT, tooth

from chb.figlib import FILL, FULL, figure


def bar(c, x, y, w, words):
    c.segment((x - w / 2, y), (x + w / 2, y), color="ink", width=2.0)
    c.text((x, y - 0.35), STRUT + words)


@figure("e1-03-enamel-rods", size=(FULL, 2.3), kind="drawing",
        alt="Three pictures. First a tooth with a bar of 5 millimetres. Then a cut through enamel with rods like the scales of a fish and a bar of 5 micrometres. Then a "
            "few flat crystals side by side with narrow gaps, and a bar of 50 nanometres.")
def rods(c):
    page(c, FULL, 2.3)
    tooth(c, 2.1, 3.0, 0.78, inside=False)
    bar(c, 2.1, 0.62, 0.95, "5 mm")
    c.text((2.1, 5.4), STRUT + "a tooth")
    # rods, 5 um across, 0.95 cm for 5 um
    x0, y0, x1, y1 = 4.7, 1.0, 8.9, 5.0
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=tint(ENAMEL, 0.88), layer=FILL)
    import math
    for row in range(-1, 9):
        for k in range(-1, 6):
            m = (x0 + 0.42 + 0.9 * (k + 0.5 * (row % 2)), y0 + 0.5 * row)
            arc = [(m[0] + 0.43 * math.cos(math.radians(a)), m[1] + 0.43 * math.sin(math.radians(a))) for a in range(0, 181, 12)]
            arc = [p for p in arc if x0 <= p[0] <= x1 and y0 <= p[1] <= y1]
            if len(arc) > 2:
                c.path(arc, color=ENAMEL, width=1.0)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="muted", width=0.6)
    bar(c, 6.8, 0.62, 0.95, "5 µm")
    c.text((6.8, 5.4), STRUT + "rods in a cut")
    # crystals 50 x 25 nm, 1.1 cm for 50 nm
    dice = random.Random(3)
    a0, b0, a1, b1 = 9.7, 1.0, 13.1, 5.0
    c.path([(a0, b0), (a1, b0), (a1, b1), (a0, b1)], closed=True, color=None, fill=tint("#0284C7", 0.88), layer=FILL)
    for i in range(3):
        for j in range(6):
            x, y = a0 + 0.08 + 1.12 * i, b0 + 0.08 + 0.655 * j
            u, v = 1.0 + dice.uniform(-0.06, 0.02), 0.55 + dice.uniform(-0.05, 0.02)
            c.path([(x + 0.12, y), (x + u - 0.12, y), (x + u, y + v / 2), (x + u - 0.12, y + v), (x + 0.12, y + v), (x, y + v / 2)], closed=True, color=ENAMEL, width=0.9,
                   fill=tint(ENAMEL, 0.68))
    c.path([(a0, b0), (a1, b0), (a1, b1), (a0, b1)], closed=True, color="muted", width=0.6)
    bar(c, 11.4, 0.62, 1.1, "50 nm")
    c.text((11.4, 5.4), STRUT + "crystals in one rod")
    for a, b in (((2.95, 4.1), (4.6, 4.1)), ((8.95, 3.0), (9.6, 3.0))):
        c.arrow(a, b, width=1.0)
