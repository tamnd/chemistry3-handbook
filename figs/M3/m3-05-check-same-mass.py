"""M3, Chapter 5, fig:idx-check-mass. Three sections with one area: a full rod, a tube and a flat strip."""

from _propmap import FULL, LOAD, METAL, arrow, figure, math, page, say, tint


@figure("m3-05-check-same-mass", size=(FULL, 2.2), kind="drawing",
        alt="Three sections of one area under a load from above. A is a full round rod. B is a tube, wider and hollow. C is a flat strip that lies on its broad side.")
def same(c):
    page(c, FULL, 2.2)
    area, y = 2.0, 2.7
    r = math.sqrt(area / math.pi)
    outer = 1.6 * r
    inner = math.sqrt(outer**2 - r * r)
    c.circle((2.3, y), r, color=METAL, width=1.0, fill=tint(METAL, 0.5))
    c.circle((6.4, y), outer, color=METAL, width=1.0, fill=tint(METAL, 0.5))
    c.circle((6.4, y), inner, color=METAL, width=1.0, fill="white")
    wide, high = 3.6, area / 3.6
    c.polygon([(11.0 - wide / 2, y - high / 2), (11.0 + wide / 2, y - high / 2), (11.0 + wide / 2, y + high / 2), (11.0 - wide / 2, y + high / 2)], color=METAL, width=1.0, fill=tint(METAL, 0.5))
    for x, top, name in ((2.3, r, "A"), (6.4, outer, "B"), (11.0, high / 2, "C")):
        arrow(c, (x, y + top + 0.95), (x, y + top + 0.05), LOAD, 2.0)
        say(c, x, 0.6, name)
