"""E3, Chapter 8. Which pigment goes into which liquid."""

from _e3_08 import FAT_LIGHT, FILL, FULL, GREEN, GREY, INK, MARK, ORANGE, RED, WATER, bent, field, figure, hexagon, page, tint, words


@figure("e3-08-carrot-and-fat", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="A clear glass with a yellow layer of oil on blue water. Chlorophyll and carotene, each with a long tail or a long "
             "row, go into the oil. An anthocyanin with a sugar goes into the water.")
def carrot_and_fat(c):
    page(c, FULL, 2.5)
    field(c, 5.0, 0.6, 8.6, 2.75, fill=tint(WATER, 0.75))
    field(c, 5.0, 2.75, 8.6, 4.75, fill=FAT_LIGHT)
    c.path([(5.0, 5.7), (5.0, 0.6), (8.6, 0.6), (8.6, 5.7)], color=GREY, width=1.8)
    words(c, 6.8, 1.0, "water", color=WATER)
    words(c, 6.8, 4.4, "oil", color="#8A6A00")


    def one(x, y, kind):
        if kind == "chlorophyll":
            c.rounded_rect(x - 0.28, y - 0.28, x + 0.28, y + 0.28, 0.06, fill=GREEN, color=INK, width=0.8, layer=MARK)
            c.path([(x + 0.28 + 0.13 * k, y - 0.2 + (0.09 if k % 2 else -0.0)) for k in range(8)], color=GREEN, width=1.6)
        elif kind == "carotene":
            c.path([(x - 0.8 + 0.13 * k, y + (0.1 if k % 2 else 0.0)) for k in range(13)], color=ORANGE, width=2.4)
        else:
            c.circle((x, y), 0.26, fill=RED, color=INK, width=0.8, layer=MARK)
            hexagon(c, x + 0.5, y, 0.24)


    for x, y, kind in ((5.5, 3.95, "chlorophyll"), (7.7, 3.7, "carotene"), (6.3, 3.15, "carotene"), (5.7, 2.2, "a"), (7.4, 1.75, "a"), (6.2, 1.45, "a"), (2.2, 4.6, "chlorophyll"), (2.4, 3.1, "carotene"), (10.9, 2.0, "a")):
        one(x, y, kind)
    words(c, 2.4, 5.2, "chlorophyll, a long tail")
    words(c, 2.4, 2.6, "carotene, a long row")
    words(c, 11.1, 1.4, "anthocyanin, a sugar")
    bent(c, (3.6, 4.5), (4.8, 4.0), -0.12, GREY)
    bent(c, (3.6, 3.15), (4.8, 3.4), 0.1, GREY)
    bent(c, (10.3, 2.05), (8.8, 1.8), -0.1, GREY)
