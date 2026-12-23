"""A2, Chapter 7, fig:shi-olive-oil. The left part of the sheet of an oil, with areas, invented."""

from _a2_07 import AXIS, FULL, GREY, STRUT, WIDE, Signal, figure, page, proton

SIGNALS = (Signal(5.34, 56, ((5.0, 4),)), Signal(5.27, 10, ((5.0, 4),)), Signal(4.29, 20, ((11.9, 1), (4.3, 1))),
           Signal(4.14, 20, ((11.9, 1), (6.0, 1))), Signal(2.77, 6, ((6.5, 2),)))


@figure("a2-07-problem-olive-oil", size=(FULL, 2.2), aspect="auto", kind="spectrum",
        alt="The part from 6 to 2.6 ppm of a proton spectrum. A broad signal near 5.3 has the area 6.6, two combs between 4.1 and 4.3 have "
            "together 4.0, and a small one at 2.77 has 0.6. At the right edge the sheet is cut.")
def oil(c):
    page(c, FULL, 2.2)
    assert sum(q.protons for q in SIGNALS[:2]) == 66 and SIGNALS[2].protons + SIGNALS[3].protons == 40
    s = proton(c, (0.4, WIDE - 0.9, 1.1, 5.4), SIGNALS, 400, 6, 2.6, (6, 5, 4, 3), axis=AXIS, width=3, top=0.72)
    for v, h, words in ((5.3, 0.76, "6.6"), (4.215, 0.5, "4.0"), (2.77, 0.16, "0.6")):
        s.name(v, h, words)
    x = WIDE - 0.9
    c.path([(x, 1.0), (x + 0.15, 1.7), (x - 0.15, 2.5), (x + 0.15, 3.3), (x - 0.15, 4.1), (x, 5.0)], color=GREY, width=1.1)
    c.text((x + 0.1, 5.3), STRUT + "cut", color="mutedtext")
