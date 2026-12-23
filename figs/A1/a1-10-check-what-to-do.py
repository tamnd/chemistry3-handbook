"""A1, Chapter 10, fig:bee-check-todo. Two samples on a scale of the absorbance."""

from _a1_10 import ANALYTE, PRODUCT, STRUT, TEA, W, cell, page, seen, tint

from chb.figlib import FULL, figure

COLOURS = "real"
at = lambda a: 1.0 + 4.6 * a


@figure("a1-10-check-what-to-do", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="A scale of the absorbance from 0 to 2.5 with a broad bar from 0.1 to 1. Sample 1, a dark cell, stands at 2.3. Sample 2, a nearly clear cell, stands at 0.02.")
def todo(c):
    page(c, FULL, 2.1)
    c.polygon([(at(0.1), 1.35), (at(1.0), 1.35), (at(1.0), 1.85), (at(0.1), 1.85)], fill=tint(PRODUCT, 0.6), color=None)
    c.segment((at(0), 1.35), (at(2.5), 1.35), color="ink", width=1.2)
    for k in range(6):
        c.segment((at(k / 2), 1.35), (at(k / 2), 1.2), color="ink", width=1.0)
        c.text((at(k / 2), 0.88), STRUT + f"{k / 2:g}")
    c.text((at(2.5), 0.32), STRUT + "absorbance", pos="left", color="mutedtext")
    for n, a, words, x in ((1, 2.3, "2.3", at(2.3) - 0.4), (2, 0.02, "0.02", at(0.02) - 0.4)):
        cell(c, x, 2.35, 0.8, 1.9, seen(TEA, a / TEA[1]))
        c.arrow((at(a), 2.25), (at(a), 1.45), color=ANALYTE, width=1.4)
        c.text((x + 0.4, 4.75), STRUT + str(n))
        c.text((x + 1.0 if n == 2 else x - 0.2, 3.2), STRUT + "$A$ = " + words, pos="right" if n == 2 else "left", color=ANALYTE)
