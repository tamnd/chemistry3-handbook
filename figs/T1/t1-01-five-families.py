"""T1, Chapter 1. The five families of boxes, by what differs between in and out."""

from _t1 import ENERGY, MASS, SUGAR, WATER, page, tint, words
from _t1_flowsheet import Sheet

from chb.figlib import FULL, MARK, figure

H = 2.15
BLUE, RED = WATER, SUGAR


def dots(c, x, y, kinds, r=0.1):
    """A small stream: round grains, or square ones for a new substance."""
    for k, kind in enumerate(kinds):
        px, py = x + 0.26 * (k - (len(kinds) - 1) / 2), y
        if kind == "new":
            c.path([(px - r, py - r), (px + r, py - r), (px + r, py + r), (px - r, py + r)], closed=True, color="ink", width=0.6,
                   fill=tint(MASS, 0.2), layer=MARK)
        else:
            c.circle((px, py), r, color="ink", width=0.6, fill=tint(BLUE if kind == "b" else RED, 0.45), layer=MARK)


@figure("t1-01-five-families", size=(FULL, H), kind="drawing",
        alt="Five boxes. Move: the same grains come out higher up. Warm or cool: the same grains come out, and heat comes in. Mix: a stream of blue and a stream of red grains go in, and one stream with both comes out. Part: one stream with both goes in, and a blue and a red one come out. Change: blue and red round grains go in, and square ones come out.")
def way(c):
    page(c, FULL, H)
    names = (("move", "the place"), ("warm or cool", "the temperature"), ("mix", "fewer streams"), ("part", "more streams"),
             ("change", "the substances"))
    y = 2.95
    for k, (name, what) in enumerate(names):
        x = 1.35 + 2.69 * k
        s = Sheet(c)
        s.unit("b", x, y, "", w=1.0, h=1.3, colour=MASS)
        words(c, x, 5.1, name)
        words(c, x, 0.72, what, colour="mutedtext")
        l, r = x - 1.2, x + 1.2
        if k == 0:
            s.go(None, (l, y - 0.4), "b", enter=-0.4)
            s.go(None, "b", (r, y + 0.4), leave=0.4)
            dots(c, x - 0.95, y - 0.72, "bb")
            dots(c, x + 0.95, y + 0.72, "bb")
        elif k == 1:
            s.go(None, (l, y), "b")
            s.go(None, "b", (r, y))
            s.go(None, (x, y - 1.75), "b", into="bottom", kind="energy")
            words(c, x + 0.2, y - 1.5, "heat", pos="right", colour=ENERGY)
            dots(c, x - 0.95, y + 0.32, "bb")
            dots(c, x + 0.95, y + 0.32, "bb")
        elif k == 2:
            for d, g in ((0.4, "bb"), (-0.4, "rr")):
                s.go(None, (l, y + d), "b", enter=d)
                dots(c, x - 0.95, y + 1.8 * d, g)
            s.go(None, "b", (r, y))
            dots(c, x + 0.95, y + 0.32, "br")
        elif k == 3:
            s.go(None, (l, y), "b")
            dots(c, x - 0.95, y + 0.32, "br")
            for d, g in ((0.4, "bb"), (-0.4, "rr")):
                s.go(None, "b", (r, y + d), leave=d)
                dots(c, x + 0.95, y + 1.8 * d, g)
        else:
            s.go(None, (l, y), "b")
            s.go(None, "b", (r, y))
            dots(c, x - 0.95, y + 0.32, "br")
            dots(c, x + 0.95, y + 0.32, ["new", "new"])
    words(c, 6.73, 0.25, "Under each box: what differs between in and out.", colour="mutedtext")
