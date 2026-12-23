"""A1, Chapter 3, fig:std-expired. A jar on a time line. The promise ends on a day, and the powder stays the same."""

from _a1_03 import GREY, RIGHT, STRUT, bottle, page, paper, tint

from chb.figlib import FULL, figure


@figure("a1-03-expired", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A line of time. Up to 30 April 2023 it is a solid bar: the maker watches the number. After this day it is dashed: nobody watches it. The same closed bottle stands before and after "
            "the day. The paper beside the second bottle is grey.")
def expired(c):
    page(c, FULL, 1.95)
    m, y = 6.7, 1.35
    c.polygon([(0.2, y - 0.12), (m, y - 0.12), (m, y + 0.12), (0.2, y + 0.12)], fill=tint(RIGHT, 0.5), color=RIGHT, width=1.0)
    c.segment((m, y), (12.9, y), color=GREY, width=1.8, dash="dashed")
    c.arrow((12.9, y), (13.3, y), color=GREY, width=1.8)
    c.segment((m, y - 0.35), (m, 4.2), color="ink", width=1.2)
    c.text((m, 4.5), STRUT + "30 April 2023")
    for x, ink, fill, line in ((2.3, RIGHT, "#FFFEF7", "#6B7280"), (8.8, GREY, "#EFEFEF", "#C4C8CE")):
        bottle(c, x, 1.75, 1.35, 2.0, ("pH",), fill="#F4F4EF", full=0.7)
        paper(c, x + 1.25, 1.75, 1.35, 1.85, fold=0.28, fill=fill, colour=ink)
        for k in range(5):
            c.segment((x + 1.45, 2.0 + 0.27 * k), (x + 2.35, 2.0 + 0.27 * k), color=line, width=0.9)
    c.text((3.45, 0.6), STRUT + "the maker watches the number", color=RIGHT)
    c.text((10.0, 0.6), STRUT + "nobody watches the number", color="mutedtext")
