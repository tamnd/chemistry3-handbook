"""E3, Chapter 12, fig:mbc-opening. Three jars and what was in each of them before."""

from _e3_12 import (
    BEER,
    CURD,
    FULL,
    GREY,
    INK,
    SOY,
    SUGAR,
    arrow,
    figure,
    gas,
    jar,
    lines,
    page,
    tint,
    words,
)


@figure("e3-12-opening-three-jars", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Three jars on a table. In the first there is thick yoghurt that was milk. In the second there is a dark sauce that was "
            "beans, wheat, salt and water. In the third there is beer with bubbles that was sugar water from barley.")
def opening_three_jars(c):
    page(c, FULL, 2.75)
    c.polygon([(0.2, 0.95), (13.26, 0.95), (13.26, 1.2), (0.2, 1.2)], fill=tint(SUGAR, 0.7), color=SUGAR, width=1.0)
    for x, was, name, fill, level in ((2.35, ("milk",), "yoghurt", CURD, 0.85), (6.73, ("beans, wheat, salt", "and water"), "soy sauce", SOY, 0.85), (11.11, ("sugar water", "from barley"), "beer", BEER, 0.78)):
        top = jar(c, x, 1.2, 2.1, 2.6, level, fill, lid=name != "beer")
        lines(c, x, 6.15, was, color="mutedtext")
        arrow(c, (x, 5.6), (x, 4.35))
        words(c, x, 0.5, name)
        if name == "beer":
            for k, (dx, dy) in enumerate(((-0.6, 0.4), (-0.3, 1.2), (0.1, 0.7), (0.35, 1.5), (0.65, 0.5), (0.6, 1.1), (-0.7, 1.7), (-0.05, 1.8))):
                gas(c, x + dx, 1.2 + dy, 0.07 + 0.015 * (k % 3))
            c.polygon([(x - 1.03, top), (x + 1.03, top), (x + 1.03, top + 0.25), (x - 1.03, top + 0.25)], fill="white", color=GREY, width=0.8)
        if name == "yoghurt":
            c.path([(x - 0.8, top), (x - 0.3, top + 0.12), (x + 0.1, top), (x + 0.5, top + 0.1), (x + 0.8, top)], color=INK, width=1.0)
