from _p8_04 import EDGE, FULL, METAL, WATER, figure, math, page, spoon, tint, words

COLOURS = "real"


@figure("p8-04-check-more-oil", size=(0.9 * FULL, 1.75), kind="drawing",
        alt="Two equal round ponds with walls, each of 1000 square metres. Above the left one is a small spoon with 1 millilitre of oil, "
            "above the right one a larger spoon with 5 millilitres.")
def ponds(c):
    page(c, 0.9 * FULL, 1.75)
    for x, name, v, s in ((3.0, "A", "1 mL", 0.6), (9.0, "B", "5 mL", 1.0)):
        for a, b, col, wd, fill in ((2.45, 0.88, METAL, 1.1, tint(METAL, 0.6)), (2.25, 0.74, EDGE, 0.9, tint(WATER, 0.7))):
            c.path([(x + a * math.cos(t * math.pi / 30), 1.05 + b * math.sin(t * math.pi / 30)) for t in range(60)], closed=True, color=col,
                   width=wd, fill=fill)
        words(c, x, 1.05, "1000 m²")
        spoon(c, x - 0.3, 2.75, s)
        words(c, x - 1.15, 2.75, v, pos="left")
        words(c, x - 2.6, 4.1, name)
