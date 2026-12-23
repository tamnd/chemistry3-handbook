"""S14, Chapter 11, fig:gia-lab-tape. A dark field, the tape on it, and the fold that makes the next print."""

import math

from _s14_11 import CARBON, LONE, STRUT, page, tint

from chb.figlib import FULL, figure

TAPE = "#F3E7BE"
EDGE = "#C9A227"


def strip(c, x0, x1, y, h=0.8):
    c.polygon([(x0, y - h / 2), (x1, y - h / 2), (x1, y + h / 2), (x0, y + h / 2)], fill=TAPE, color=EDGE, width=1.0)


def field(c, x, y, pale=0.0, a=0.5):
    c.polygon([(x - a / 2, y - a / 2), (x + a / 2, y - a / 2), (x + a / 2, y + a / 2), (x - a / 2, y + a / 2)], fill=tint(CARBON, pale), color=None)


@figure("s14-11-lab-tape", size=(FULL, 2.2), kind="apparatus",
        alt="Three steps from above. 1: a pencil fills a square of 1 cm on paper. 2: the end of a strip of tape lies on the dark square, and the free end is held. "
            "3: the strip has a grey print 0, and an arrow shows how it folds over to the clean place beside it. There lies the paler print 1, then the paler print 2, and clean places follow.")
def lab_tape(c):
    page(c, FULL, 2.2)
    c.polygon([(0.2, 1.1), (3.4, 1.1), (3.4, 5.0), (0.2, 5.0)], fill="white", color="ink", width=1.0)
    field(c, 1.55, 2.7, a=1.0)
    c.text((1.55, 1.85), STRUT + "1 cm")
    a = math.radians(55)
    u, n = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    t = (2.0, 3.0)

    def at(d, s):
        return t[0] + d * u[0] + s * n[0], t[1] + d * u[1] + s * n[1]

    c.polygon([at(0, 0), at(0.45, 0.16), at(0.45, -0.16)], fill="#E9D3A7", color="ink", width=0.8)
    c.polygon([at(0.45, 0.16), at(2.1, 0.16), at(2.1, -0.16), at(0.45, -0.16)], fill="#2B6CB0", color="ink", width=0.8)
    c.polygon([at(0, 0), at(0.16, 0.057), at(0.16, -0.057)], fill=CARBON, color=None)
    c.polygon([(4.2, 1.1), (7.4, 1.1), (7.4, 5.0), (4.2, 5.0)], fill="white", color="ink", width=1.0)
    strip(c, 4.55, 8.3, 3.05, h=1.3)
    field(c, 5.35, 3.05, 0.15, a=1.0)
    c.arrow((8.0, 3.85), (7.6, 4.65), color=LONE, width=1.6)
    c.text((8.62, 5.0), STRUT + "pull slowly", color=LONE)
    strip(c, 9.1, 13.3, 2.7, h=1.0)
    for k, pale in enumerate((0.15, 0.45, 0.68)):
        field(c, 9.65 + 0.8 * k, 2.7, pale, a=0.62)
        c.text((9.65 + 0.8 * k, 1.85), STRUT + str(k))
    for k in range(3, 5):
        x = 9.65 + 0.8 * k
        c.path([(x - 0.31, 2.39), (x + 0.31, 2.39), (x + 0.31, 3.01), (x - 0.31, 3.01)], closed=True, color="muted", width=0.7, dash="dashed")
    for k in range(2):
        x = 9.65 + 0.8 * k
        c.path([(x + 0.4 - 0.4 * math.cos(s), 3.35 + 0.42 * math.sin(s)) for s in (math.pi * j / 20 for j in range(21))], color=LONE, width=1.3, arrow="->")
    c.text((11.2, 4.25), STRUT + "fold, press, open", color=LONE)
    for x, words in ((1.8, "1. fill a square"), (5.9, "2. lift it"), (11.2, "3. split it")):
        c.text((x, 0.45), STRUT + words)
