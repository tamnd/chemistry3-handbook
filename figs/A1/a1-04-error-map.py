"""A1, Chapter 4, fig:spc-error-map. Where the short formula for a weak acid is good, on a map of the concentration and the constant."""

from _a1_04 import ANALYTE, GREY, PKA, PRODUCT, STRUT, error_map, page

from chb.figlib import FULL, figure

ACID = PKA["ethanoic acid"][0]


@figure("a1-04-error-map", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A map with the concentration from 1 to 10^-9 mol/L to the right and the pKa from 0 to 14 up. A green triangle at the left has its corners at pKa 1.3 and 13.4 "
            "and its tip near 10^-6 mol/L and pKa 7.4. Four dots for ethanoic acid lie in a row at 4.76: two inside, two outside to the right.")
def field(c):
    page(c, FULL, 2.9)
    f = error_map(c, (0.95, 1.2, 8.9, 6.45))
    c.text(f(2.1, 8.9), STRUT + "short formula", color=PRODUCT)
    c.text(f(2.1, 7.6), STRUT + "good to 0.05", color=PRODUCT)
    for x in (1, 3, 5, 7):
        c.circle(f(x, ACID), 0.13, n=24, fill=ANALYTE, color="white", width=0.8)
    c.text(f(7.3, ACID), STRUT + "ethanoic acid", pos="right", color=ANALYTE)
    for y, head, a, b in ((11.5, "true pH lower", "The water gives more", "protons than the acid."),
                          (2.7, "true pH higher", "Too many molecules", "of the acid are split.")):
        c.text((f(5.3, 0)[0], f(0, y)[1]), STRUT + head, pos="right")
        c.text((9.3, f(0, y)[1]), STRUT + a, pos="right", color=GREY)
        c.text((9.3, f(0, y)[1] - 0.48), STRUT + b, pos="right", color=GREY)
