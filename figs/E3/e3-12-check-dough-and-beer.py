"""E3, Chapter 12, fig:mbc-check-dough. A table with empty fields for bread and beer."""

from _e3_12 import (
    BEER,
    FULL,
    GREY,
    SOY,
    SUGAR,
    figure,
    jar,
    page,
    smooth,
    tint,
    words,
)


@figure("e3-12-check-dough-and-beer", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="A table with two rows, bread and beer, and two columns, the gas and the alcohol. All four fields are empty and wait "
            "for the words stays or leaves.")
def check_dough_and_beer(c):
    page(c, FULL, 2.1)
    for k, name in enumerate(("the gas", "the alcohol")):
        words(c, 6.35 + 4.6 * k, 4.85, name)
    c.path(smooth([(0.8, 2.95), (0.65, 3.5), (1.1, 4.05), (1.9, 4.15), (2.7, 4.05), (3.15, 3.5), (3.0, 2.95)]), color=SUGAR, fill=tint(SUGAR, 0.45), width=1.4)
    c.segment((0.8, 2.95), (3.0, 2.95), color=SUGAR, width=1.4)
    for x in (1.4, 1.9, 2.4):
        c.path([(x - 0.12, 3.9), (x + 0.12, 3.45)], color=SOY, width=1.4)
    words(c, 3.3, 3.5, "bread", "right")
    top = jar(c, 1.9, 0.75, 1.3, 1.75, 0.75, BEER, lid=False)
    c.polygon([(1.27, top), (2.53, top), (2.53, top + 0.2), (1.27, top + 0.2)], fill="white", color=GREY, width=0.8)
    words(c, 3.3, 1.6, "beer", "right")
    for y in (3.5, 1.6):
        for x in (6.35, 10.95):
            c.rounded_rect(x - 1.9, y - 0.75, x + 1.9, y + 0.75, 0.1, fill="white", color=GREY, width=1.2, dash="dashed")
