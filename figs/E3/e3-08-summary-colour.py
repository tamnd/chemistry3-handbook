"""E3, Chapter 8. The five pigments of the chapter."""

from _e3_08 import BEET, BLUE, BRIGHT, BROWN, FULL, GREEN, GREY, OLIVE, ORANGE, PINK, PURPLE, RED, SEA, TOMATO, VIOLET, YELLOW, figure, page, swatch, words


@figure("e3-08-summary-colour", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="A table of five rows. Myoglobin sits in meat and goes into water, a guest and the charge of the iron change it. "
             "Chlorophyll sits in leaves and goes into fat, warmth and acid change it. Anthocyanins sit in cabbage and berries "
             "and go into water, pH, water and metal change them. Carotenoids sit in carrots and tomatoes and go into fat, acid "
             "does nothing and radicals cut the row. Betalains sit in beetroot and go into water, heat changes them.")
def summary_colour(c):
    page(c, FULL, 3.5)
    heads = ((0.3, "pigment"), (3.4, "its colours"), (6.35, "where"), (8.6, "goes into"), (10.3, "what changes it"))
    for x, name in heads:
        words(c, x, 8.35, name, pos="right", color="mutedtext")
    c.segment((0.2, 7.95), (13.25, 7.95), color=GREY, width=0.9)
    rows = (("myoglobin", (PURPLE, BRIGHT, BROWN, PINK), ("meat",), "water", ("the guest,", "one electron")),
            ("chlorophyll", (GREEN, OLIVE), ("leaves, beans",), "fat", ("warmth and acid",)),
            ("anthocyanins", (RED, VIOLET, BLUE, SEA, YELLOW), ("cabbage,", "berries"), "water", ("pH, water,", "metal ions")),
            ("carotenoids", (ORANGE, TOMATO), ("carrot,", "tomato"), "fat", ("not acid,", "but radicals")),
            ("betalains", (BEET,), ("beetroot",), "water", ("heat",)))
    for k, (name, colors, where, into, change) in enumerate(rows):
        y = 7.2 - 1.5 * k
        words(c, 0.3, y, name, pos="right")
        for j, color in enumerate(colors):
            swatch(c, 3.65 + 0.52 * j, y, color, 0.46, 0.7)
        for x, two in ((6.35, where), (10.3, change)):
            for j, line in enumerate(two):
                words(c, x, y + (len(two) - 1) * 0.22 - 0.44 * j, line, pos="right")
        words(c, 8.6, y, into, pos="right")
        if k < 4:
            c.segment((0.2, y - 0.75), (13.25, y - 0.75), color="#D1D5DB", width=0.6)
