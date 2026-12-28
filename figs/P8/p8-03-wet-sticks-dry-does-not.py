from _p8_03 import EDGE, FILL, GLASS, GREY, MAIN, METAL, PULL, STRUT, WATER, area, box, floor, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"


def glass(c, x, y):
    """A drinking glass from the side, with a thick bottom."""
    out = [(x - 0.95, y), (x + 0.95, y), (x + 1.15, y + 3.0), (x + 1.02, y + 3.0), (x + 0.84, y + 0.35), (x - 0.84, y + 0.35),
           (x - 1.02, y + 3.0), (x - 1.15, y + 3.0)]
    c.path(out, closed=True, color=METAL, width=1.1, fill=tint(GLASS, 0.6), layer=MAIN)


@figure("p8-03-wet-sticks-dry-does-not", size=(FULL, 2.35), kind="drawing",
        alt="Left, a dry glass a little above a table, with a long arrow up. Middle, a glass with a thin film of water between its bottom and "
            "the table. Right, the edge of this film from near: water between two plates at a distance d, with a surface that is hollow, "
            "and arrows of the air that press the plates together.")
def wet_sticks(c):
    page(c, FULL, 2.35)
    y = 1.5
    floor(c, 0.2, 6.6, y, "#C9B79C", 0.35)
    glass(c, 1.7, y + 0.35)
    c.arrow((1.7, y + 1.3), (1.7, y + 2.9), color=GREY, width=1.4)
    c.text((1.7, 0.6), STRUT + "dry: lifts off")
    glass(c, 5.0, y + 0.1)
    area(c, [(4.0, y), (6.0, y), (5.93, y + 0.1), (4.07, y + 0.1)], WATER, 0.9, FILL)
    c.segment((4.0, y + 0.05), (6.0, y + 0.05), color=EDGE, width=2.0, layer=MAIN)
    c.text((5.0, 0.6), STRUT + "wet: is held")
    # from near
    x0, x1, b, t = 7.9, 13.2, 1.5, 4.9
    c.circle((5.98, y + 0.05), 0.2, color=GREY, width=0.8)
    c.segment((6.1, y + 0.23), (x0, t), color=GREY, width=0.6, dash="dotted")
    c.segment((6.1, y - 0.12), (x0, b), color=GREY, width=0.6, dash="dotted")
    box(c, x0, b, x1, b + 0.75, "#C9B79C", 0.6)
    box(c, x0, t - 0.75, x1, t, GLASS, 0.6)
    lo, hi = b + 0.75, t - 0.75
    r = (hi - lo) / 2
    import math
    arc = [(10.9 - r * math.cos(math.radians(a)), (lo + hi) / 2 + r * math.sin(math.radians(a))) for a in range(-90, 91, 3)]
    area(c, [(x0, lo), *arc, (x0, hi)], WATER, 0.75, FILL)
    c.path(arc, color=EDGE, width=1.6)
    c.segment((x0, lo), (x1, lo), color=METAL, width=1.2)
    c.segment((x0, hi), (x1, hi), color=METAL, width=1.2)
    c.text((8.85, (lo + hi) / 2), STRUT + "water")
    c.text((12.2, (lo + hi) / 2 + 0.55), STRUT + "air", color=GREY)
    c.arrow((11.3, lo), (11.3, hi), color="ink", width=0.8, both=True)
    c.label((11.35, (lo + hi) / 2), "d", pos="right")
    for x in (8.6, 9.6, 10.6):
        c.arrow((x, t + 0.8), (x, t + 0.08), color=PULL, width=1.5)
        c.arrow((x, b - 0.8), (x, b - 0.08), color=PULL, width=1.5)
    c.text((11.0, t + 0.45), STRUT + "the air presses", pos="right", color=PULL)
    c.text((11.0, b - 0.45), STRUT + "and from below", pos="right", color=PULL)
