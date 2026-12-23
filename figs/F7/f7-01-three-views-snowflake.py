"""F7, Chapter 1, fig:kal-three-views. A snow crystal: the photograph 814 of Wilson Bentley, a ring of six molecules of water in ice, and the count of the moves."""

import math

from _f7 import MIRROR, TURN
from _f7_01 import polar

from chb.figlib import FULL, elements, figure, photo
from chb.figlib import chem as ch


@figure("f7-01-three-views-snowflake", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of a snow crystal. What you see: a photograph of a crystal with a wide middle and six short arms. What the particles do: six oxygen atoms with hydrogen atoms between them stand in a ring. What the symbols say: 6 turns and 6 mirrors are 12 moves.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    p = photo.read("photos/snow-star-814")
    w = 7.6 if p.width >= p.height else 7.6 * p.width / p.height
    photo.show(see, p, width=w, at=(5 - w / 2, 8.4), bar=False, credit=False)
    ring = [polar(2.9, 90 + 60 * k, (5, 4.6)) for k in range(6)]
    for k, a in enumerate(ring):
        b = ring[(k + 1) % 6]
        do.segment(a, b, color="muted", width=0.9, dash="dashed")
        h = (a[0] + 0.36 * (b[0] - a[0]), a[1] + 0.36 * (b[1] - a[1]))
        do.segment(a, h, width=1.4)
        elements.atom(do, h, "H", 0.38, "none")
    for a in ring:
        elements.atom(do, a, "O", 0.66)
    for y, t, color in ((7.2, r"6\;\text{turns}", TURN), (5.3, r"+\;6\;\text{mirrors}", MIRROR), (3.0, r"=\;12\;\text{moves}", "ink")):
        symbols.label((5, y), t, pos="center", color=color)
    assert math.isclose(math.dist(ring[0], ring[1]), 2.9)
