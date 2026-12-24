"""F7, Chapter 13, fig:wlp-two-tiles. The two rhombs and a floor that a rule makes of them."""

import math

from _f7_13 import TILE_A, TILE_B, cut, page, penrose, rect

from chb.figlib import FULL, figure


@figure("f7-13-two-tiles-no-step", size=(FULL, 3.3), kind="drawing",
        alt="On the left a thick rhomb with angles of 72 and 108 degrees and a thin one with angles of 36 and 144 degrees, with equal sides. On the right a floor of many such rhombs without a gap, with stars and wheels that come again and again but in no fixed step.")
def f(c):
    page(c, FULL, 3.3)
    for y, w, fill in ((5.0, 72, TILE_A), (2.1, 36, TILE_B)):
        t, s = math.radians(w / 2), 1.45
        p = [(1.95 - s * math.cos(t), y), (1.95, y - s * math.sin(t)), (1.95 + s * math.cos(t), y), (1.95, y + s * math.sin(t))]
        c.path(p, closed=True, color="ink", fill=fill, width=1.1)
        c.label((p[0][0] + 0.55 if w == 72 else p[0][0] - 0.33, y), rf"{w}^\circ", pos="center", size="small")
        c.label((1.95, p[3][1] + (-0.42 if w == 72 else 0.25)), rf"{180 - w}^\circ", pos="center", size="small")
    c.text((1.95, 3.55), "thick", size="small")
    c.text((1.95, 1.1), "thin", size="small")
    box, s, o = (4.35, 0.15, 13.35, 8.2), 0.74, (8.1, 3.7)
    tiles, _ = penrose(6)
    for thick, pts in tiles:
        got = cut([(o[0] + s * x, o[1] + s * y) for x, y in pts], box)
        if len(got) > 2:
            c.path(got, closed=True, color="ink", fill=TILE_A if thick else TILE_B, width=0.6)
    c.path(rect(*box), closed=True, color="ink", width=1.0)
