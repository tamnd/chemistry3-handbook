"""F2, Chapter 9, fig:tlc-pencil-not-ink. The start line in pencil and in ink, after the run."""

from _f2_09 import BLUE, FRONT, HIGH, LOW, RED, VIOLET, YELLOW, page, spot, strip, tint

from chb.figlib import WIDE, figure


@figure("f2-09-pencil-not-ink", size=(WIDE, 2.4), kind="apparatus",
        alt="Two strips after the run. On the first the pencil line is where it was, and a yellow and a blue spot stand above it. On the second the line has run up the paper as violet and red bands, "
            "which lie over the places of the two spots.")
def pencil_not_ink(c):
    page(c, WIDE, 2.4)
    k = 0.058
    for i, x in enumerate((2.2, 7.4)):
        p = strip(c, (x, 0.75), k, w=26, h=86, start=16, front=FRONT, spots=[], pencil=i == 0)
        if i:
            for y0, y1, colour, a in ((-1, 9, RED, 0.8), (3, 7, RED, 0.6), (24, 44, VIOLET, 0.82), (29, 40, VIOLET, 0.62)):
                c.path([p(0.4, y0), p(25.6, y0), p(25.6, y1), p(0.4, y1)], closed=True, color=None, fill=tint(colour, a))
        for y, colour in ((LOW, YELLOW), (HIGH, BLUE)):
            spot(c, p(13, y), colour, 3.4 * k, 2.9 * k)
        c.text((x + 13 * k, 0.3), ("(a) pencil", "(b) felt pen")[i], gap=0)
        c.text((p(27, 0)[0], p(0, 0)[1]), "start" if i == 0 else "start?", pos="right", gap=0, size="footnotesize")
