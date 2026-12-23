"""S14, Chapter 7, fig:rng-cloud. The six shared electrons above and below the flat ring. The shape is drawn by hand."""

import math

from _s14 import page
from _s14_06 import built
from _s14_07 import FLAT, SHARED

from chb.figlib import FULL, figure, tint

BONDS = [(k, (k + 1) % 6, 1) for k in range(6)] + [(k, k + 6, 1) for k in range(6)]
H = [(2.481 * math.sin(math.radians(60 * k)), 0.0, 2.481 * math.cos(math.radians(60 * k))) for k in range(6)]


@figure("s14-07-cloud-over-and-under", size=(FULL, 2.35), kind="orbital",
        alt="The flat ring of benzene with six carbon and six hydrogen atoms, seen a little from above. A pale cloud with the form of a ring lies above it, "
            "and a second one lies below it. Words beside them say: cloud above, plane of the ring, cloud below.")
def cloud(c):
    page(c, FULL, 2.35)
    x, y, s, tilt = 5.2, 3.0, 1.15, 24

    def bun(h):
        n = [math.radians(a) for a in range(0, 361, 4)]
        up, f = y + h, math.sin(math.radians(tilt))
        for r, colour, edge in ((2.15, tint(SHARED, 0.62), SHARED), (0.72, "white", SHARED)):
            c.path([(x + r * s * math.cos(a), up + r * s * f * math.sin(a) + (0.0 if r > 1 else 0.05)) for a in n], closed=True, fill=colour,
                   color=edge, width=0.9)

    bun(-1.62)
    built(c, [("C", p) for p in FLAT] + [("H", p) for p in H], BONDS, turn=12, tilt=tilt, scale=s, at=(x, y), k=0.62)
    bun(1.62)
    for h, words in ((1.62, "cloud above"), (0.0, "plane of the ring"), (-1.62, "cloud below")):
        c.segment((8.85, y + h), (9.6, y + h), color="muted", width=0.8)
        c.text((9.75, y + h), words, pos="right", gap=0, size="small")
