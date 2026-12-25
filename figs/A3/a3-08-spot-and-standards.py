"""A3, Chapter 8, fig:ppr-row. Four standards and an unknown on one plate."""

from _a3_08 import FIRST, GREY, PAPER, PENCIL, model, oval, page, words

from chb.figlib import FULL, figure

H = 2.9


@figure("a3-08-spot-and-standards", size=(FULL, H), kind="drawing",
        alt="One plate with five spots at the same height. The standards 2, 4, 6 and 8 get darker from left to right. The unknown, marked with a question mark, "
            "stands apart and is as dark as something between 4 and 6.")
def row(c):
    page(c, FULL, H)
    pale = lambda m: 0.93 - 0.78 * (m / 8) ** 0.75
    x0, x1, y0, y1 = 0.6, 12.9, 1.15, 6.2
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=PAPER, color="ink", width=1.1)
    c.segment((x0, 1.9), (x1, 1.9), color=PENCIL, width=1.0)
    c.segment((x0, 5.7), (x1, 5.7), color=PENCIL, width=1.0)
    for x, m, t in ((2.0, 2, "2"), (4.2, 4, "4"), (6.4, 6, "6"), (8.6, 8, "8"), (11.4, 5, "?")):
        oval(c, x, 3.9, 0.52, 0.46, FIRST, pale(m))
        c.segment((x, 1.8), (x, 2.0), color=PENCIL, width=1.0)
        words(c, x, 0.7, t)
    c.segment((10.0, y0), (10.0, y1), color=GREY, width=0.8, dash="dashed")
    words(c, 5.3, 6.65, "known amounts")
    words(c, 11.4, 6.65, "unknown")
    model(c, 13.3, 7.1)
