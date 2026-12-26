"""T2, Chapter 4, fig:mfx-leaf-pores. A pore in the skin of a leaf, cut open, with carbon dioxide on its way in and vapour on its way out."""

from _t2 import MARK, STILL, WATER, page, tint, words
from _t2_04 import ROOM, math, random, rect

from chb.figlib import FULL, figure


@figure("t2-04-leaf-pores", size=(FULL, 3.0), kind="drawing",
        alt="The skin of a leaf cut open. A gap between two green cells forms a short tube. Blue dots of water vapour go up and out "
            "through it, dark dots of carbon dioxide go down and in. Under the skin is damp air between wet cells.")
def views(c):
    page(c, FULL, 3.0)
    green = "#3F7D3A"
    for x0, x1 in ((0.5, 4.0), (7.6, 11.1)):
        n = 3
        for i in range(n):
            a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n
            rect(c, a, 3.6, b, 4.8, colour=green, fill=green, k=0.85, width=0.9)
        c.segment((x0, 4.87), (x1, 4.87), color=STILL, width=2.4)
    for s in (-1, 1):
        m = 5.8 + 1.22 * s
        c.path([(m + 0.6 * math.cos(2 * math.pi * k / 40), 4.2 + 0.72 * math.sin(2 * math.pi * k / 40)) for k in range(41)], closed=True, color=green, width=1.1, fill=tint(green, 0.45))
    for x, y, r in ((1.3, 1.5, 0.75), (3.0, 1.35, 0.7), (4.7, 1.45, 0.7), (6.5, 1.35, 0.72), (8.3, 1.5, 0.75), (10.1, 1.4, 0.75)):
        c.circle((x, y), r + 0.06, color=WATER, width=1.6, fill=tint(green, 0.7))
    rng = random.Random(12)
    seen = []
    for room, n, colour in (((0.7, 2.45, 10.9, 3.45), 26, WATER), ((5.35, 3.6, 6.25, 5.0), 7, WATER), ((3.6, 5.2, 8.0, 6.6), 8, WATER), ((5.35, 3.6, 6.25, 5.0), 2, "ink"), ((0.8, 5.2, 10.9, 6.6), 12, "ink"), ((0.8, 2.45, 10.9, 3.45), 4, "ink")):
        left = n
        while left:
            p = (rng.uniform(room[0], room[2]), rng.uniform(room[1], room[3]))
            if all(math.dist(p, q) > 0.24 for q in seen):
                seen.append(p)
                left -= 1
                c.circle(p, 0.07, fill=colour, color=colour, width=0.3, layer=MARK)
    c.arrow((5.45, 3.3), (4.9, 5.75), color=WATER, width=1.6)
    c.arrow((6.7, 5.75), (6.15, 3.3), color="ink", width=1.6)
    words(c, 11.3, 6.2, ["dry air"], pos="right", colour=ROOM)
    words(c, 11.3, 5.0, "a layer of wax", pos="right", colour=STILL)
    words(c, 11.3, 4.2, "the skin", pos="right", colour=green)
    words(c, 11.3, 2.95, "damp air", pos="right", colour=WATER)
    words(c, 11.3, 1.5, "wet cells", pos="right", colour=green)
    words(c, 0.6, 7.15, "vapour goes out", pos="right", colour=WATER)
    words(c, 6.3, 7.15, "carbon dioxide comes in", pos="right")
