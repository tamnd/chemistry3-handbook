"""P2, Chapter 12, fig:cor-coulometer-1960. The silver cell of Craig and his co-authors, drawn after figure 1 of the paper.

The sizes in cm come from page 384: the anode beaker is 5 wide and 8 high, the other two are 7 wide and 9 high, the
siphons have a bore of 2.1 and 5 between the legs. The heights of the siphons and of the liquids are ours.
"""

import math

from _p2_12 import WATER
from _p2_12_push import ELECTRON, SILVER, electron, plate

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import elements as el
from chb.figlib import physics as ph


def beaker(c, x, w, h, full):
    c.path([(x, 0), (x + w, 0), (x + w, full), (x, full)], closed=True, color=None, fill=tint(WATER, 0.8), layer=BACK)
    c.segment((x, full), (x + w, full), color="muted", width=0.5)
    c.path([(x - 0.25, h + 0.15), (x, h - 0.2), (x, 0), (x + w, 0), (x + w, h - 0.2), (x + w + 0.25, h + 0.15)], width=1.1)


def siphon(c, x, y0, y1, bore=2.1, gap=5.0):
    """A bent tube filled with liquid, its legs gap apart from the inner wall to the inner wall."""
    def bow(r):
        m = x + bore + gap / 2
        return [(m - r * math.cos(math.pi * i / 24), y1 + r * math.sin(math.pi * i / 24)) for i in range(25)]
    out, inn = bow(gap / 2 + bore), bow(gap / 2)
    pts = [(x, y0), *out, (x + 2 * bore + gap, y0), (x + bore + gap, y0), *inn[::-1], (x + bore, y0)]
    c.path(pts, closed=True, color=None, fill=tint(WATER, 0.8), layer=BACK)
    c.path([(x, y0), *out, (x + 2 * bore + gap, y0)], width=0.9)
    c.path([(x + bore, y0), *inn, (x + bore + gap, y0)], width=0.9)


@figure("p2-12-coulometer-1960", size=(FULL, 2.9), kind="apparatus",
        alt="Three beakers in a row, joined by two bent tubes full of liquid. In the left beaker hangs a net of platinum, "
            "joined to the minus side of a source. The middle beaker is empty of metal. In the right, smaller beaker "
            "hangs a sheet of silver, joined to the plus side, and a silver ion leaves it.")
def cell(c):
    beaker(c, -0.6, 7, 9, 6.5)
    beaker(c, 9.2, 7, 9, 6.5)
    beaker(c, 18.8, 5, 8, 6.2)
    siphon(c, 3.6, 1.6, 9.6)
    siphon(c, 13.2, 1.6, 9.6)
    for i in range(6):                                                       # the net: 4 cm wide, 5 cm high
        c.segment((-0.1 + 0.62 * i, 1.0), (-0.1 + 0.62 * i, 6.0), color="muted", width=0.6)
    for i in range(9):
        c.segment((-0.1, 1.0 + 0.625 * i), (3.0, 1.0 + 0.625 * i), color="muted", width=0.6)
    plate(c, 22.8, 3.0, 23.05, 9.0, SILVER)
    top = 16.4
    ph.wire(c, [(1.4, 6.0), (1.4, top), (10.6, top)])
    ph.wire(c, [(22.92, 9.0), (22.92, top), (13.6, top)])
    k = 12.1
    ph.wire(c, [(10.6, top), (k - 0.3, top)])
    ph.wire(c, [(k + 0.3, top), (13.6, top)])
    c.segment((k - 0.3, top - 0.6), (k - 0.3, top + 0.6), width=2.4)
    c.segment((k + 0.3, top - 1.1), (k + 0.3, top + 1.1), width=1.1)
    c.text((k - 1.0, top + 1.1), "$-$")
    c.text((k + 1.0, top + 1.1), "$+$")
    for x0, x1 in ((21.6, 15.6), (9.4, 2.8)):
        c.arrow((x0, top + 0.9), (x1, top + 0.9), color=ELECTRON, width=1.0)
        for t in (0.25, 0.75):
            electron(c, (x0 + t * (x1 - x0), top), 0.4)
    el.atom(c, (20.9, 1.15), "Ag", r=0.95, charge=1)
    c.arrow((22.8, 2.8), (21.85, 1.75), width=1.0)
    c.text((2.9, -1.1), "platinum net")
    c.text((12.7, -1.1), "no metal")
    c.text((21.3, -1.1), "silver, weighed")
    c.segment((25.2, 0), (25.2, 5), width=0.9)
    for y in (0, 5):
        c.segment((24.9, y), (25.5, y), width=0.9)
    c.text((25.7, 2.5), "5 cm", pos="right", gap=0)

