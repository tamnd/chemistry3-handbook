"""E3, Chapter 12, fig:mbc-check-milk. Three foods from the same milk."""

from _e3_12 import (
    CURD,
    FULL,
    GREY,
    INK,
    arrow,
    figure,
    jar,
    page,
    wedge,
    words,
)


@figure("e3-12-check-same-milk", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="From one bottle of milk three arrows lead to three foods. The first is a jar with a white jelly. The second is a wedge "
            "of cheese without holes. The third is a wedge of cheese with four holes.")
def check_same_milk(c):
    page(c, FULL, 2.4)
    c.polygon([(0.6, 1.9), (2.1, 1.9), (2.1, 3.7), (1.65, 4.3), (1.65, 4.8), (1.05, 4.8), (1.05, 4.3), (0.6, 3.7)], fill="white", color=INK, width=1.3)
    words(c, 1.35, 1.4, "one milk")
    for x in (4.5, 8.0, 11.65):
        c.path([(2.35, 5.3), (x, 5.3), (x, 4.6)], color=GREY, width=1.6, arrow="->")
    c.segment((1.35, 4.95), (1.35, 5.3), color=GREY, width=1.6)
    c.segment((1.35, 5.3), (2.4, 5.3), color=GREY, width=1.6)
    jar(c, 4.5, 1.9, 1.8, 2.2, 0.85, CURD, lid=False)
    wedge(c, 8.0, 2.1, 2.7, 1.6)
    wedge(c, 11.65, 2.1, 2.7, 1.6, holes=True)
    for x, name in ((4.5, "food 1"), (8.0, "food 2"), (11.65, "food 3")):
        words(c, x, 1.4, name)
    words(c, 6.73, 0.5, "drawn as an idea, not to scale", color="mutedtext")
