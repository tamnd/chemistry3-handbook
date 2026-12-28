"""M3, Chapter 11, Section 11.2. Larger ions in the skin of a glass, and the stress through a thin plate."""

# names
from _m3 import CERAMIC, METAL, PULL, line, page, plot, rect, says, words
from _micro import cells, middle, starts

from chb.figlib import BACK, FILL, FULL, MAIN, MARK, figure, tint
# end

H = 2.75


@figure("m3-11-larger-ions-in-a-skin", size=(FULL, H), kind="drawing",
        alt="Left, the net of a glass near its face as grey dots and lines without a pattern. In the gaps near the face sit large blue balls, deeper inside small orange ones, and arrows along the face show that the skin is pressed. Right, a graph of the stress against the place through a plate of 0.7 millimetres: minus 600 megapascals in two thin skins of 0.05 millimetres, plus 100 megapascals in all of the inside.")
def draw(c):
    page(c, FULL, H)
    w, h, x0, y0 = 5.6, 4.1, 0.55, 1.25
    skin = 1.55                                               # the depth of the skin in the picture
    polys = cells(starts(38, w, h, seed=4, near=0.8), w, h)
    rect(c, x0, y0, x0 + w, y0 + h, colour=None, width=0, fill="#F1F5F9", layer=BACK)
    rect(c, x0, y0 + h - skin, x0 + w, y0 + h, colour=None, width=0, fill=tint(PULL, 0.86), layer=BACK)
    for p in polys:
        c.polygon([(x0 + x, y0 + y) for x, y in p], fill=None, color="#94A3B8", width=1.3, layer=FILL)
    for p in polys:
        for x, y in p:
            if 0.02 < x < w - 0.02 and 0.02 < y < h - 0.02:
                c.circle((x0 + x, y0 + y), 0.055, fill="#64748B", color="#64748B", width=0.3)
        x, y = middle(p)
        if not (0.35 < x < w - 0.35 and 0.3 < y < h - 0.3):
            continue
        if y > h - skin:
            c.circle((x0 + x, y0 + y), 0.276, fill="#BFDBFE", color=PULL, width=1.3, layer=MARK)
        else:
            c.circle((x0 + x, y0 + y), 0.204, fill="#FBD9B8", color=CERAMIC, width=1.3, layer=MARK)
    c.segment((x0, y0 + h), (x0 + w, y0 + h), width=2.0, layer=MARK)
    words(c, x0 + w / 2, y0 + h + 0.72, "the face of the glass")
    for s, a in ((1, x0 + 0.1), (-1, x0 + w - 0.1)):
        c.path([(a, y0 + h + 0.3), (a + 1.3 * s, y0 + h + 0.3)], arrow="->", color=PULL, width=2.2, layer=MARK)
    c.circle((0.85, 0.7), 0.204, fill="#FBD9B8", color=CERAMIC, width=1.3)
    words(c, 1.2, 0.7, "sodium", pos="right")
    c.circle((3.05, 0.7), 0.276, fill="#BFDBFE", color=PULL, width=1.3)
    words(c, 3.45, 0.7, "potassium", pos="right")
    at = plot(c, (8.2, 1.75, 13.0, 5.75), (0, 0.7), (-600, 200), (0, 0.2, 0.4, 0.6), (-600, -400, -200, 0, 200), "place in the plate, mm", "stress, MPa", grid=True)
    line(c, at, [(0, 0), (0.7, 0)], colour="ink", width=1.0)
    for a, b, v, colour in ((0, 0.05, -600, PULL), (0.05, 0.65, 100, CERAMIC), (0.65, 0.7, -600, PULL)):
        (p, q), (u, z) = at(a, 0), at(b, v)
        rect(c, p, min(q, z), u, max(q, z), colour=colour, width=1.4, fill=tint(colour, 0.75), layer=FILL)
    words(c, *at(0.35, 150), "pulled", colour=CERAMIC)
    words(c, *at(0.35, -330), ["the two skins", "are pressed"], colour=PULL)
    says(c, 13.35, 0.3, "model with chosen numbers")
