"""O3, Chapter 11, fig:ipr-answer-return. A hundred openings and where they go, with arrows as wide as their shares."""

from _o3_11 import (
    INKS,
    LEFT_OVER,
    OUT,
    STRUT,
    UNDER,
    math,
    model,
    np,
    page,
    tint,
    whole,
    words,
)
from chb.figlib import FULL, figure


@figure("o3-11-answer-return", size=(FULL, 2.2), kind="map",
        alt="A broad band of 100 openings goes from R X to the pair. There it divides. A narrower band of 37 or 38 goes on to the product, and a wider band of 62 or 63 turns down and back to R X.")
def views(c):
    page(c, FULL, 2.2)
    wide = 1.5
    on = 0.375 * wide
    x0, x1, top = 2.3, 6.3, 4.6
    c.path([(x0, top - wide), (x1, top - wide), (x1, top), (x0, top)], closed=True, color=None, fill=tint(INKS[0], 0.7), layer=UNDER)
    c.path([(x1, top - on), (10.3, top - on), (10.3, top - on - 0.22), (10.95, top - on / 2), (10.3, top + 0.22), (10.3, top), (x1, top)], closed=True, color=None, fill=tint(LEFT_OVER, 0.55), layer=UNDER)
    r = wide - on
    outer, inner = r + 0.35, 0.35
    m = (x1, top - wide - 0.35)
    arc = [(m[0] + outer * math.sin(u), m[1] + outer * math.cos(u)) for u in np.linspace(0, math.pi, 40)]
    back = [(m[0] + inner * math.sin(u), m[1] + inner * math.cos(u)) for u in np.linspace(math.pi, 0, 40)]
    y0, y1 = m[1] - outer, m[1] - inner
    c.path([*arc, (3.0, y0), (3.0, y0 - 0.2), (2.15, (y0 + y1) / 2), (3.0, y1 + 0.2), (3.0, y1), *back], closed=True, color=None, fill=tint(OUT, 0.6), layer=UNDER)
    c.text((4.3, top - wide / 2), STRUT + "100 bonds open")
    c.text((8.7, top - on / 2), STRUT + "37 or 38 go on")
    c.text((4.8, (y0 + y1) / 2), STRUT + "62 or 63 come home")
    whole(c, 1.15, top - wide / 2, 0.38, right="X")
    whole(c, 1.0, (y0 + y1) / 2, 0.38, right="X")
    words(c, 11.15, top - on / 2, "product")
    words(c, 8.35, m[1] + 0.1, "the pair:")
    words(c, 8.35, m[1] - 0.35, "here the ways part", "mutedtext")
    model(c, 13.3, 0.2)
