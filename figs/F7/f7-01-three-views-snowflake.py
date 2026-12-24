"""F7, Chapter 1, fig:kal-three-views. A snow crystal: the photograph 814 of Wilson Bentley, a ring of six molecules of water in ice, and the count of the moves."""

import math

from _f7 import MIRROR, TURN, page
from _f7_01 import polar

from chb.figlib import FULL, elements, figure, photo


@figure("f7-01-three-views-snowflake", size=(FULL, 2.3), kind="three-views",
        alt="Three views of a snow crystal. What you see: a photograph of a crystal with a wide middle and six short arms. What the particles do: six oxygen atoms with hydrogen atoms between them stand in a ring. What the symbols say: 6 turns and 6 mirrors are 12 moves.")
def views(c):
    page(c, FULL, 2.3)
    for x, words in ((2.2, "what you see"), (6.8, "what the particles do"), (11.2, "what the symbols say")):
        c.text((x, 5.45), words)
    p = photo.read("photos/snow-star-814")
    w = min(4.0, 4.6 * p.width / p.height)
    photo.show(c, p, width=w, at=(2.2 - w / 2, 4.95), bar=False, credit=False)
    ring = [polar(1.75, 90 + 60 * k, (6.8, 2.6)) for k in range(6)]
    for k, a in enumerate(ring):
        b = ring[(k + 1) % 6]
        c.segment(a, b, color="muted", width=0.9, dash="dashed")
        h = (a[0] + 0.36 * (b[0] - a[0]), a[1] + 0.36 * (b[1] - a[1]))
        c.segment(a, h, width=1.4)
        elements.atom(c, h, "H", 0.2, "none")
    for a in ring:
        elements.atom(c, a, "O", 0.33)
    for y, t, color in ((3.8, r"6\;\text{turns}", TURN), (2.9, r"+\;6\;\text{mirrors}", MIRROR), (1.8, r"=\;12\;\text{moves}", "ink")):
        c.label((11.2, y), t, pos="center", color=color)
    assert math.isclose(math.dist(ring[0], ring[1]), 1.75)
