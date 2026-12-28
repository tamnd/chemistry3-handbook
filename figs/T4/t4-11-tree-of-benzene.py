"""T4, Chapter 11, fig:btx-tree-of-benzene. The benzene of the United States in 1997 as bands, in million tonnes (doebtx2000)."""

from _t4_11 import FULL, INTO, OXY, POLY, RING, USA, WOOL, arrow, band, f, figure, page, says, tint, words

H = 3.6
CM = 0.72                                                          # centimetres for a million tonnes


@figure("t4-11-tree-of-benzene", size=(FULL, H), kind="drawing",
        alt="A band of benzene, 6.8 million tonnes made and about 0.5 bought or counted twice, splits into three: 4.6 to ethylbenzene, styrene and polystyrene; 1.7 to cumene, phenol and "
            "propanone; 0.9 to cyclohexane and nylon.")
def draw(c):
    page(c, FULL, H)
    total = sum(INTO.values())
    x0, x1, x2 = 2.4, 6.6, 9.6
    top = 7.65
    made = USA["benzene"] * CM
    c.polygon([(x0 - 0.35, top - made), (x0, top - made), (x0, top), (x0 - 0.35, top)], fill=RING, color=RING, width=0.8)
    c.polygon([(x0 - 0.35, top - total * CM), (x0, top - total * CM), (x0, top - made), (x0 - 0.35, top - made)], fill="#ffffff", color=RING, width=0.9)
    words(c, x0 - 0.5, top - made / 2, ["benzene", "made: 6.8"], pos="left")
    words(c, x0 - 0.5, top - made - 0.25, ["the gap:", "0.5"], pos="left", colour="mutedtext")
    y, goal = top, (6.55, 3.05, 1.05)
    names = (("ethylbenzene", "4.6", ["styrene, then", "polystyrene:", "cups, housings"], POLY), ("cumene", "1.7", ["phenol and", "propanone:", "resins, solvents"], OXY),
             ("cyclohexane", "0.9", ["nylon:", "ropes, tights"], WOOL))
    for (what, n, end, ink), v, g in zip(names, INTO.values(), goal, strict=True):
        w = v * CM
        band(c, x0, y - w / 2, x1, g, w, ink)
        c.polygon([(x1, g - w / 2), (x2, g - w / 2), (x2, g + w / 2), (x1, g + w / 2)], fill=tint(ink, 0.45), color=ink, width=0.8)
        high = w > 1
        words(c, (x1 + x2) / 2, g if high else g + w / 2 + 0.28, f"{what}: {n}")
        arrow(c, [(x2 + 0.1, g), (x2 + 0.75, g)], colour=ink)
        words(c, x2 + 0.85, g, end, pos="right")
        y -= w
    says(c, 13.45, 8.75, "computed from the tonnes of the products, 1997, million tonnes")
