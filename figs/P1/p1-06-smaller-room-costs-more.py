"""P1, Chapter 6, fig:orb-smaller-room-costs-more. Still picture of the moving one: rooms of 2, 1 and 0.5 nm on one scale of
length and one scale of energy, with the levels up to 7 eV."""

import math

from _p1_06 import HC, NEG, SHADE
from _p1_06b import TEAL, box

from chb.figlib import WIDE, figure

ROOMS = (2.0, 1.0, 0.5)
assert [round(box(1, r), 2) for r in ROOMS] == [0.09, 0.38, 1.50]
assert [round(HC / (3 * box(1, r)), -1) for r in ROOMS] == [4400, 1100, 270]


@figure("p1-06-smaller-room-costs-more", size=(WIDE, 2.75), kind="graph", aspect="auto",
        alt="Three rooms side by side on one scale of energy from 0 to 7 electronvolts. The room of 2 nanometres has eight "
            "levels close together, the lowest at 0.09. The room of 1 nanometre has four, the lowest at 0.38. The room of "
            "half a nanometre has two, at 1.50 and 6.02. An arrow marks the first jump in each room; it is longest in the "
            "smallest room.")
def smaller_room(c):
    s, k, x = 0.66, 2.3, 0.0
    top = 7.0 * s
    c.segment((-0.6, 0), (-0.6, top), color="ink", width=0.8)
    for e in range(0, 8):
        c.segment((-0.6, e * s), (-0.7, e * s), color="ink", width=0.6)
        if e % 2 == 0:
            c.text((-0.7, e * s), str(e), pos="left", gap=3, size="footnotesize")
    c.text((-0.6, top), "eV", pos="above", gap=4)
    for r in ROOMS:
        w = k * r
        for a, d in ((x, -1), (x + w, 1)):
            c.polygon([(a, 0), (a + 0.12 * d, 0), (a + 0.12 * d, top), (a, top)], color=None, fill="#C9CED6")
            c.segment((a, 0), (a, top), color="ink", width=0.8)
        c.segment((x, 0), (x + w, 0), color="muted", width=0.6, dash="dashed")
        j = 1
        while box(j, r) < 7:
            y = box(j, r) * s
            c.segment((x, y), (x + w, y), color=TEAL if j < 3 else SHADE, width=1.5 if j < 3 else 0.8)
            j += 1
        amp = min(0.2, 0.5 * box(1, r) * s + 0.09)
        c.path([(x + w * i / 60, box(1, r) * s + amp * math.sin(math.pi * i / 60)) for i in range(61)], color=TEAL, width=0.8)
        c.arrow((x + w * 0.8, box(1, r) * s), (x + w * 0.8, box(2, r) * s), color=NEG, width=1.3)
        c.text((x + w / 2, 0), f"{r:g} nm", pos="below", gap=5)
        x += w + 1.15
