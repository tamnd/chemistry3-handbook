"""A3, Chapter 1, fig:ins-into-blank. The sample and its blank: all is the same, and only the substance is missing."""

from _a3 import STRUT, cross, dot, hook, page
from _a3_01 import cell
from chb.figlib import FULL, figure

ANALYTES = ((0.45, 0.5), (1.3, 0.9), (0.8, 1.45), (1.65, 1.6), (0.4, 1.9), (1.2, 2.05))
SALT = ((0.85, 0.35), (1.7, 0.45), (0.35, 1.15), (1.05, 1.3), (1.75, 1.15), (0.85, 2.1), (1.65, 2.15), (0.85, 0.85))


@figure("a3-01-what-goes-into-a-blank", size=(FULL, 2.3), kind="drawing",
        alt="Two cups with the same water. The left one is the sample: it holds full blue dots, the substance, and squares, the salt. The right one is the blank: "
            "it holds the same squares and no dots. A list between them: the same cup, the same water, the same salt, the same steps have a tick; the substance has a cross.")
def blank(c):
    page(c, FULL, 2.3)
    for x, name, full in ((0.6, "sample", True), (10.7, "blank", False)):
        cell(c, x, 1.2, 2.15, 3.2, level=0.8)
        for p in SALT:
            dot(c, x + p[0], 1.2 + p[1], "disturbance", 0.1)
        if full:
            for p in ANALYTES:
                dot(c, x + p[0], 1.2 + p[1], "analyte", 0.13)
        c.text((x + 1.07, 0.7), STRUT + name)
    for k, t in enumerate(("the same cup", "the same water", "the same salt", "the same steps", "the substance")):
        y = 4.75 - 0.85 * k
        c.text((5.15, y), STRUT + t, pos="right", gap=0)
        hook(c, 4.4, y, 0.17)
        if k < 4:
            hook(c, 9.0, y, 0.17)
        else:
            cross(c, 9.0, y, 0.15)
    c.segment((4.1, 1.78), (9.3, 1.78), color="light", width=0.8)
