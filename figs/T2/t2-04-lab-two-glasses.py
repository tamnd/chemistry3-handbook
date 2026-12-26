"""T2, Chapter 4, fig:mfx-lab-two-glasses. The two cups of the lab with their depths, and the kitchen scale."""

from _t2 import GREY, MAIN, page, tint, words
from _t2_04 import filled, measure, rect

from chb.figlib import FULL, figure


@figure("t2-04-lab-two-glasses", size=(FULL, 2.6), kind="apparatus",
        alt="Two equal cups stand on a shelf. In the first the water is 1.5 centimetres below the rim, in the second 7 centimetres. "
            "A kitchen scale stands beside them.")
def views(c):
    page(c, FULL, 2.6)
    rect(c, 0.4, 0.9, 13.0, 1.15, colour="#8A6D3B", fill="#C9A66B", k=0.4, width=0.9)
    k = 0.42                                                            # cm of the drawing for 1 cm of the cup
    for x, depth, name in ((1.0, 1.5, "1.5 cm"), (5.7, 7.0, "7 cm")):
        h = 9.5 * k
        filled(c, x, 1.15, 6.7 * k, h, h - depth * k)
        measure(c, (x + 6.7 * k + 0.25, 1.15 + h), (x + 6.7 * k + 0.25, 1.15 + h - depth * k), name)
        c.segment((x + 6.7 * k + 0.05, 1.15 + h), (x + 6.7 * k + 0.45, 1.15 + h), color=GREY, width=0.6)
        c.segment((x + 6.7 * k + 0.05, 1.15 + h - depth * k), (x + 6.7 * k + 0.45, 1.15 + h - depth * k), color=GREY, width=0.6)
    words(c, 1.0 + 3.35 * k, 5.7, "cup 1")
    words(c, 5.7 + 3.35 * k, 5.7, "cup 2")
    c.polygon([(9.7, 1.15), (12.7, 1.15), (12.4, 2.0), (10.0, 2.0)], color=GREY, width=1.0, fill=tint(GREY, 0.8))
    rect(c, 9.8, 2.1, 12.6, 2.25, colour=GREY, fill=GREY, k=0.5, width=0.8)
    c.segment((11.2, 2.0), (11.2, 2.1), color=GREY, width=2.0)
    rect(c, 10.6, 1.35, 11.8, 1.8, colour=GREY, fill="#FFFFFF", k=0, width=0.6, layer=MAIN)
    words(c, 11.2, 1.575, "0 g")
    words(c, 11.2, 2.65, "kitchen scale")
    words(c, 0.4, 0.45, "a shelf without sun and wind", pos="right", colour="mutedtext")
