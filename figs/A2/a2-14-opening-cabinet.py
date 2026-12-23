"""A2, Chapter 14, fig:cld-opening. The cabinet with its thirty-one drawers and the sheet of drawer 2."""

from _a2 import MASS, RIGHT, WITNESS, WRONG, page, tint
from _a2_14 import tex, words

from chb.figlib import FULL, figure

H = 3.3


@figure("a2-14-opening-cabinet", size=(FULL, H), aspect="auto", kind="story",
        alt="A cabinet with thirty numbered drawers in three rows: ten for warming up, twelve of the usual size and eight for an evening. Drawer 2 is "
            "open, and a sheet of paper with three lines stands in it. Below the rows is one wide drawer, number 31, with a seal.")
def opening_cabinet(c):
    page(c, FULL, H)
    x0, x1 = 2.9, 13.2
    c.rounded_rect(x0 - 0.25, 0.25, x1 + 0.2, 6.55, 0.12, color=MASS, width=1.6, fill=tint(MASS, 0.86))
    y, first = 6.3, 1
    for count, ink, say in ((10, RIGHT, ("ten to", "warm up")), (12, WITNESS["proton"], ("twelve of the", "usual size")), (8, WITNESS["infrared"], ("eight for", "an evening"))):
        w = (x1 - x0) / count
        words(c, 1.3, y - 0.55, say[0], ink)
        words(c, 1.3, y - 0.97, say[1], ink)
        for k in range(count):
            n, x = first + k, x0 + k * w
            c.rounded_rect(x + 0.05, y - 1.4, x + w - 0.05, y, 0.05, color=ink, width=1.0, fill=tint(ink, 0.55 if n == 2 else 0.88))
            words(c, x + w / 2, y - 0.48, str(n))
            c.segment((x + w / 2 - 0.16, y - 1.05), (x + w / 2 + 0.16, y - 1.05), color="ink", width=2.0)
        first += count
        y -= 1.5
    c.rounded_rect(x0 + 0.05, 0.45, x1 - 0.05, y, 0.05, color=WRONG, width=1.6, fill=tint(WRONG, 0.9))
    words(c, x0 + 0.5, (y + 0.45) / 2, "31")
    c.circle(((x0 + x1) / 2, (y + 0.45) / 2), 0.36, color=WRONG, fill=tint(WRONG, 0.45), width=1.4)
    c.segment((x0 + 1.1, (y + 0.45) / 2), ((x0 + x1) / 2 - 0.36, (y + 0.45) / 2), color=WRONG, width=2.4)
    c.segment(((x0 + x1) / 2 + 0.36, (y + 0.45) / 2), (x1 - 0.6, (y + 0.45) / 2), color=WRONG, width=2.4)
    words(c, 1.3, 1.25, "one that", WRONG)
    words(c, 1.3, 0.83, "is sealed", WRONG)
    # the sheet that stands in the open drawer 2
    a = x0 + 1.03
    c.polygon([(a + 0.12, 6.12), (a + 4.3, 6.12), (a + 4.3, 8.2), (a + 0.12, 8.2)], color="ink", width=0.8, fill="white")
    words(c, a + 0.35, 7.83, tex("C4H8O2") + ", in heavy water", pos="right")
    words(c, a + 0.35, 7.23, "190.6 \\quad 39.7 \\quad 22.1", WITNESS["carbon"], pos="right")
    words(c, a + 0.35, 6.63, "2.37 \\quad 1.05", WITNESS["proton"], pos="right")
