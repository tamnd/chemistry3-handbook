"""A1, Chapter 2, fig:sep-check-correct. A blank, a portion, and an equal portion with 5.0 micrograms added."""

from _a1_02 import ANALYTE, GREY, STRUT, TITRANT, box, lines, page, tint

from chb.figlib import FULL, figure

H = 1.75
BLANK, PORTION, ADDED, BOTH = 0.6, 5.4, 5.0, 9.4
assert abs((BOTH - PORTION) / ADDED - 0.80) < 1e-9 and abs((PORTION - BLANK) / 0.80 - 6.0) < 1e-9


@figure("a1-02-check-correct-it", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three bars that lie on their sides, iron found in micrograms: the blank 0.6, the portion 5.4, an equal portion with 5.0 micrograms added 9.4.")
def check(c):
    page(c, FULL, H)
    k, x0 = 0.72, 4.9
    for y, v, colour, words in ((3.45, BLANK, GREY, ("blank of all steps",)), (2.25, PORTION, ANALYTE, ("portion",)),
                                (1.05, BOTH, TITRANT, ("equal portion,", r"5.0 $\mu$g added"))):
        box(c, x0, y - 0.32, x0 + k * v, y + 0.32, fill=tint(colour, 0.5), color=colour, width=1.1)
        lines(c, x0 - 0.2, y, words, pos="left")
        c.text((x0 + k * v + 0.12, y), STRUT + f"{v} $\\mu$g", pos="right")
    c.segment((x0, 0.45), (x0, 4.05), color="ink", width=1.0)
