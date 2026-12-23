"""A1, Chapter 13, fig:ubg-sheet. The sheet to copy for the tablet, in the order of the work."""

from _a1_08 import empty
from _a1_13 import STRUT, W, page, sheet
from chb.figlib import FULL, figure

H, FIT = 3.6, 0.905


@figure("a1-13-lab-tablet-sheet", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A sheet with empty fields: three concentrations of the thiosulfate, their mean and standard deviation; the iodine; five tablets, their mean and standard deviation; the mean without the blank; the recovery; "
            "a table of the budget with the four sources, u, u squared and share; and a sentence for the result.")
def fields(c):
    page(c, FULL, H)
    sheet(c, 0.1, 0.1, W - 0.1, 9.04)
    left, first = 0.35, 3.75

    def at(y):
        return 0.1 + FIT * (y - 0.1)

    def row(y, name, n, unit, wide=1.2, x=first):
        y = at(y)
        c.text((left, y), STRUT + name, pos="right")
        for k in range(n):
            empty(c, x + k * (wide + 0.15) + wide / 2, y, wide, 0.52)
        c.text((x + n * (wide + 0.15), y), STRUT + unit, pos="right", color="mutedtext")
        return x + n * (wide + 0.15)

    row(9.35, "1  thiosulfate, runs", 3, "mol/L")
    for y, unit in ((8.7, "mol/L"), (6.75, "mg")):
        x = row(y, "    mean and $s$", 2, unit)
    row(8.05, "2  iodine", 1, "mol/L")
    row(7.4, "3  tablets", 5, "mg")
    row(6.1, "4  without the blank", 1, "mg")
    row(5.45, "5  recovery", 1, r"\%")
    c.text((left, at(4.75)), STRUT + "6  the budget", pos="right")
    xs = (first, first + 2.4, first + 4.5, first + 6.6, first + 8.9)
    for k, t in enumerate(("source", r"$u$, \%", "$u^2$", r"share, \%")):
        c.text(((xs[k] + xs[k + 1]) / 2, at(4.75)), STRUT + t, color="mutedtext")
    c.segment((xs[0], at(4.45)), (xs[-1], at(4.45)), color="muted", width=0.9)
    for i, t in enumerate(("iodine", "end point", "glass", "repeats", "together")):
        y = at(4.12 - 0.58 * i)
        c.text((xs[0] + 0.1, y), STRUT + t, pos="right")
        for k in (1, 2, 3):
            if not (i == 4 and k == 3):
                empty(c, (xs[k] + xs[k + 1]) / 2, y, 1.7, 0.42)
        if i == 3:
            c.segment((xs[0], y - 0.26), (xs[-1], y - 0.26), color="muted", width=0.6)
    y = at(0.75)
    c.text((left, y), STRUT + "7  the sentence", pos="right")
    empty(c, first + 0.7, y, 1.4, 0.52)
    c.text((first + 1.7, y), r"$\pm$")
    empty(c, first + 2.7, y, 1.4, 0.52)
    c.text((first + 3.55, y), r"$\mathrm{mg}, \quad k =$", pos="right")
    empty(c, first + 5.75, y, 1.0, 0.52)
    assert x
