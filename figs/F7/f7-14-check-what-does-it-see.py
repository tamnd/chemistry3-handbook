"""F7, Chapter 14, fig:flx-check-see. Three molecules, and how long each stays in one shape."""

from _f7_14 import BLUE, ORANGE, chair, five, model, page, solid

from chb.figlib import FULL, figure

PHOSPHANE = [(z, x, y) for x, y, z in solid("phosphane")]


@figure("f7-14-check-what-does-it-see", size=(FULL, 2.3), kind="molecule-3d",
        alt="Three molecules with the time that each stays in one shape. A, phosphorus pentafluoride: 4 times ten to the minus eleven seconds. B, cyclohexane: 3.6 times ten to the minus six seconds. C, phosphane: 1.6 times ten to the ten seconds.")
def three(c):
    page(c, FULL, 2.3)
    five(c, (24, 16, 0.95, (2.2, 3.3)), order=("F",) * 5, fills=(ORANGE, ORANGE, BLUE, BLUE, BLUE), r=0.28)
    chair(c, (20, 16, 0.72, (6.75, 3.3)))
    model(c, (-8, 16, 1.15, (11.3, 3.7)), PHOSPHANE, ((0, 1), (0, 2), (0, 3)), ("", "H", "H", "H"), ("",) + ("#FFFFFF",) * 3, 0.27, "P")
    for x, letter, tex in ((2.2, "A", r"4\times10^{-11}\ \text{s}"), (6.75, "B", r"3.6\times10^{-6}\ \text{s}"), (11.3, "C", r"1.6\times10^{10}\ \text{s}")):
        c.text((x - 1.75, 5.35), letter)
        c.label((x, 0.6), tex, pos="center")
