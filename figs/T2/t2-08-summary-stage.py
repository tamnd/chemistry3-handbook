"""T2, Chapter 8, fig:eqs-summary-stage. The four ideas of the chapter in small pictures."""

from _t2 import GREY, STILL, WATER
from _t2_08 import CHAIN, dot, down, page, pot, rect, square, vapour, words

from chb.figlib import FULL, figure


@figure("t2-08-summary-stage", size=(FULL, 3.3), kind="drawing",
        alt="Four small pictures. A box with two streams in and two streams out that agree. The square with its curve. Three pots of "
            "falling size of which each keeps something. Three pots over each other with a way back for the liquid.")
def views(c):
    page(c, FULL, 3.3)
    for x, name in ((1.8, "a stage"), (5.3, "a map"), (8.7, "a chain"), (11.9, "a way back")):
        words(c, x, 7.55, name)
    rect(c, 1.1, 2.9, 2.5, 4.9, colour="ink", fill=GREY, k=0.88, width=1.5)
    for y, k in ((4.4, WATER), (3.4, STILL)):
        c.arrow((0.25, y), (1.08, y), color=k, width=1.6)
        c.arrow((2.52, y), (3.35, y), color=k, width=1.6)
    words(c, 1.8, 1.4, ["what leaves", "agrees"])
    g = square(c, 4.2, 2.8, 2.3, names=False, ticks=[])
    dot(c, g(0.5, vapour(0.5)))
    words(c, 5.3, 1.4, ["one point for", "each liquid"])
    for i, (w, h) in enumerate(((1.5, 1.2), (1.0, 0.9), (0.65, 0.65))):
        y = (2.65, 4.45, 5.95)[i]
        pot(c, 8.7 - w / 2, y, w, h, CHAIN[i][0], fire=False)
        if i < 2:
            c.arrow((8.7, y + h), (8.7, (2.65, 4.45, 5.95)[i + 1]), color=WATER, width=1.6)
    words(c, 8.7, 1.4, ["purer,", "and less"])
    for i in range(3):
        y = 2.65 + 1.55 * i
        pot(c, 11.3, y, 1.2, 0.95, down(2, 3)[2 - i][0], fire=False)
        if i < 2:
            c.arrow((11.6, y + 0.95), (11.6, y + 1.55), color=WATER, width=1.6)
        if i:
            c.path([(12.5, y + 0.25), (12.8, y + 0.25), (12.8, y - 0.85), (12.5, y - 0.85)], color=STILL, width=1.5, arrow="->")
    c.path([(12.0, 6.7), (12.0, 7.05), (12.8, 7.05), (12.8, 6.3), (12.5, 6.3)], color=STILL, width=1.5, arrow="->")
    words(c, 11.9, 1.4, ["purer,", "and it goes on"])
