"""F6, Chapter 5, fig:tpo-plate-explained. Fig. 2 of Plate IV in section, with the letters of 1789 and the names of today."""

from _f6_05 import FIRE, FULL, GLASS, GREY, INK, METAL, SOURCE, STONE, WOOD, bell, box, figure, math, page, say, smooth, tint

OUT, UP, END = 2.95, 3.45, 4.45                                   # the liquid outside and inside the bell, and the end of the neck
assert OUT < UP < END


@figure("f6-05-plate-explained", size=(FULL, 3.15), aspect="auto", kind="apparatus",
        alt="A section through an old apparatus. At the left a round furnace M M N N with a glass bulb A sunk half into it and "
            "liquid metal at its bottom. The neck goes up at B, over at C, down to D under the rim of a glass bell and up again to "
            "its end E inside the bell. The bell F G stands in a dish R R S S with mercury. Inside the bell the liquid stands at L "
            "L, higher than outside, and the end E is above it.")
def plate_explained(c):
    page(c, FULL, 3.15)
    # the furnace: two walls, a floor and a grate, with the glow under the bulb
    wall = tint(STONE, 0.55)
    box(c, 1.6, 1.0, 5.2, 2.55, tint(FIRE, 0.88))
    for x0, x1 in ((1.0, 1.6), (5.2, 5.8)):
        box(c, x0, 0.6, x1, 4.6, wall, GREY, 0.9)
    box(c, 1.0, 0.6, 5.8, 1.0, wall, GREY, 0.9)
    c.segment((1.6, 1.75), (5.2, 1.75), color=INK, width=1.4, dash="dotted")
    for k in range(11):
        c.circle((1.85 + 0.31 * k, 1.92 + 0.07 * (k % 2)), 0.15, n=16, color=FIRE, fill=tint(FIRE, 0.35 + 0.15 * (k % 3)), width=0.5)
    # the dish on its table, with the liquid in it and under the bell
    c.segment((8.0, 0.35), (8.0, 1.6), color=WOOD, width=2.6)
    c.segment((11.9, 0.35), (11.9, 1.6), color=WOOD, width=2.6)
    box(c, 7.4, 1.6, 12.5, 1.8, tint(WOOD, 0.45), WOOD, 1.0)
    metal = tint(METAL, 0.45)
    box(c, 7.75, 1.95, 12.15, OUT, metal)
    box(c, 9.2, 1.95, 11.6, UP, metal)
    c.path([(7.75, 3.7), (7.75, 1.95), (12.15, 1.95), (12.15, 3.7)], color=GLASS, width=2.2)
    # the bell
    bell(c, 9.2, 11.6, 2.35, 3.6, fill=None)
    c.segment((9.24, UP), (11.56, UP), color=METAL, width=1.2)
    c.segment((7.79, OUT), (9.17, OUT), color=METAL, width=1.2)
    c.segment((11.63, OUT), (12.11, OUT), color=METAL, width=1.2)
    # the bulb with its neck
    neck = smooth([(3.45, 5.4), (3.7, 6.25), (4.6, 6.75), (5.8, 6.3), (7.0, 4.9), (8.0, 3.2), (8.65, 2.25), (9.4, 2.17), (9.95, 2.6), (10.05, 3.6), (10.05, END)])
    c.path(neck, color=GLASS, width=8.5)
    c.circle((3.4, 4.45), 1.35, n=60, color=GLASS, fill="#F4F9FC", width=1.4)
    c.path(neck, color="#F4F9FC", width=6.0)
    low = [(3.4 + 1.31 * math.cos(math.radians(a)), 4.45 + 1.31 * math.sin(math.radians(a))) for a in range(222, 319, 4)]
    c.polygon(low, color=METAL, fill=metal, width=0.8)
    c.segment((9.77, END), (10.33, END), color="#F4F9FC", width=2.0)
    # the letters of 1789
    for word, x, y in (("A", 3.4, 4.75), ("B", 3.2, 6.35), ("C", 6.75, 5.95), ("D", 8.5, 1.4), ("E", 10.05, END + 0.3), ("F", 9.55, 6.0), ("G", 11.25, 6.0), ("L", 9.0, UP), ("L", 11.8, UP),
                       ("M", 0.75, 4.55), ("M", 6.05, 4.55), ("N", 0.75, 0.8), ("N", 6.05, 0.8), ("R", 7.28, 3.3), ("R", 12.4, 3.65), ("S", 7.5, 2.1), ("S", 12.4, 2.1)):
        say(c, x, y, rf"\textit{{{word}}}", color=SOURCE, size="normalsize")
    # the names of today
    say(c, 3.4, 4.3, "bulb")
    say(c, 3.4, 3.33, "metal")
    say(c, 3.4, 1.38, "furnace")
    say(c, 4.6, 7.2, "neck")
    say(c, 10.4, 6.45, "bell")
    say(c, 10.4, 5.45, "air")
    say(c, 10.75, 2.35, "mercury")
    say(c, 11.0, 1.4, "dish")
    c.arrow((10.95, UP + 0.02), (10.95, END - 0.02), color=SOURCE, width=1.3)
    c.segment((10.35, END), (11.2, END), color=SOURCE, width=0.8, dash="dashed")
    c.path([(11.05, 4.0), (12.0, 4.3)], color=SOURCE, width=0.7)
    say(c, 12.62, 5.5, ["the end E", "is above", "the liquid"], color=SOURCE, lead=0.4)
