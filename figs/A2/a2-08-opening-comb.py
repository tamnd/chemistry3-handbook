"""A2, Chapter 8, fig:cpl-opening. Two combs of 4-ethylphenol, measured, with a pair of dividers on each."""

from _a2_08 import AXIS, FULL, GREY, STRUT, dividers, figure, measured, page, places, sheet

UNIT = 72                                        # centimetres for one ppm, the same for both parts


@figure("a2-08-opening-comb", size=(FULL, 3.1), aspect="auto", kind="spectrum",
        alt="Two parts of a measured proton spectrum side by side at the same scale. Left, from 2.44 to 2.36 ppm, four lines, low, high, high, low. "
            "Right, from 1.11 to 1.03 ppm, three lines, the middle one twice as high. A pair of dividers stands on two neighbouring lines of each, equally open.")
def opening(c):
    page(c, FULL, 3.1)
    for x0, left, right, ticks, words in ((0.4, 2.442, 2.356, (2.44, 2.42, 2.40, 2.38, 2.36), "two hydrogens"), (7.35, 1.105, 1.031, (1.10, 1.08, 1.06, 1.04), "three hydrogens")):
        s = sheet(c, (x0, x0 + UNIT * (left - right), 1.15, 5.3), left, right, ticks, axis="")
        high = measured(c, s, 681)
        ls = places(681, left, right)
        a, b = ls[1], ls[2]
        if len(ls) == 3:
            a, b = ls[0], ls[1]
        y = s.y(max(high(a), high(b))) + 0.25
        dividers(c, s.x(a), s.x(b), y, 1.7)
        c.text((s.box[0] + (0.05 if x0 < 1 else 3.5), 4.9), STRUT + words, color=GREY, pos="right", gap=0)
    c.text((6.73, 0.2), STRUT + AXIS)
    c.arrow((4.4, 7.3), (8.6, 7.3), color="ink", width=1.2)
    c.text((6.5, 7.3), STRUT + "the same opening", pos="above")
