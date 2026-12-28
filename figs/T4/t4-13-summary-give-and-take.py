"""T4, Chapter 13: the four accounts of a cluster"""

from _t4_13 import arrow, BACK, bar, ENERGY, EQUATION, figure, FIRE, firm, FULL, GREY, MASS, page, rect, SPLIT, words, WRONG

H = 2.35


@figure("t4-13-summary-give-and-take", size=(FULL, H), kind="drawing",
        alt="Four panels. Matter: the waste of a maker goes to a neighbour. Heat: three steps from 500 over 150 to 60 °C. Carbon: a bar with a large part from the equation and a small part from the fire. Risk: one firm rests and its neighbour stops.")
def f(c):
    page(c, FULL, H)
    for x, title in ((1.85, "matter"), (5.2, "heat"), (8.55, "carbon"), (11.9, "risk")):
        rect(c, x - 1.55, 0.3, x + 1.55, 5.6, colour="light", width=1.0, layer=BACK)
        words(c, x, 5.2, title)
    firm(c, 1.85, 4.05, "maker", MASS, 1.9, 0.75)
    firm(c, 1.85, 2.1, "neighbour", MASS, 1.9, 0.75)
    arrow(c, [(1.85, 3.65), (1.85, 2.5)], width=1.8)
    words(c, 1.85, 0.85, ["waste becomes", "a raw material"])
    for k, t in enumerate(("500 °C", "150 °C", "60 °C")):
        firm(c, 4.6 + 0.6 * k, 4.2 - 0.95 * k, t, ENERGY, 1.35, 0.6, 0.6 + 0.13 * k)
    words(c, 5.2, 0.85, ["hot first,", "then warm"])
    a, b = SPLIT["ammonia"]
    s = 1.75
    bar(c, 7.7, 1.55, 8.5, 1.55 + s * a, EQUATION)
    bar(c, 7.7, 1.55 + s * a, 8.5, 1.55 + s * (a + b), FIRE)
    words(c, 8.6, 1.55 + s * a / 2, "equation", pos="right", colour=EQUATION)
    words(c, 8.6, 1.55 + s * (a + b / 2), "fire", pos="right", colour=FIRE)
    words(c, 8.55, 0.85, ["two parts,", "two cures"])
    firm(c, 11.9, 4.05, "rests", GREY, 1.9, 0.75)
    firm(c, 11.9, 2.1, "stops", WRONG, 1.9, 0.75)
    arrow(c, [(11.9, 3.65), (11.9, 2.5)], colour=GREY, dash="dashed")
    words(c, 11.9, 0.85, ["a link is", "also a rope"])
