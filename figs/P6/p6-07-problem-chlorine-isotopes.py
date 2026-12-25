"""P6, Chapter 7, fig:keq-chlorine. Three kinds of chlorine molecules, and an empty drawing for their shares."""

from _p6_07 import FULL, GREY, MANY, MARK, SMALL, WAY, page, tint, words

from chb.figlib import figure


@figure("p6-07-problem-chlorine-isotopes", size=(FULL, 2.6), kind="drawing",
        alt="Left: three molecules of two balls each, 35 with 35, 35 with 37, and 37 with 37. Right: an empty graph with the masses 70, 72 and 74 "
            "and an axis for the share from 0 to 60 percent. The bars are to be drawn.")
def f(c):
    page(c, FULL, 2.6)
    for i, two in enumerate(((35, 35), (35, 37), (37, 37))):
        y = 5.4 - 1.75 * i
        for k, m in zip((-1, 1), two):
            color = WAY if m == 35 else MANY
            c.circle((1.9 + 0.5 * k, y), 0.6, color=color, width=1.0, fill=tint(color, 0.93 if m == 35 else 0.62), layer=MARK)
            words(c, 1.9 + 0.55 * k, y, str(m), color=color)
        words(c, 3.4, y, f"mass {sum(two)}", pos="right", size=SMALL)
    x0, y0, k = 7.0, 1.3, 0.075
    c.arrow((x0, y0), (x0, y0 + 5.0), width=0.9)
    c.segment((x0, y0), (13.0, y0), width=0.9)
    for v in (0, 20, 40, 60):
        c.segment((x0 - 0.1, y0 + k * v), (x0, y0 + k * v), width=0.9)
        words(c, x0 - 0.2, y0 + k * v, str(v), pos="left", size=SMALL)
        if v:
            c.segment((x0, y0 + k * v), (13.0, y0 + k * v), color=GREY, width=0.4)
    for i, m in enumerate((70, 72, 74)):
        c.segment((8.3 + 1.8 * i, y0 - 0.1), (8.3 + 1.8 * i, y0), width=0.9)
        words(c, 8.3 + 1.8 * i, y0 - 0.38, str(m), size=SMALL)
    words(c, x0 + 0.25, y0 + 5.0, "share in \\%", pos="right")
    words(c, 10.1, 0.3, "mass of the molecule")
