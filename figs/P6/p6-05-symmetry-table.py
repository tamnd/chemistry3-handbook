"""P6, Chapter 5, fig:stp-symmetry-table. The symmetry number of ten molecules, and what it takes from the entropy."""

from _p6_05 import ENERGY, FULL, GREY, R, SMALL, TEX, log, page, rect, words

from chb.figlib import figure

ROWS = (("CO", "a line, two different ends", 1), ("HD", "the same", 1), ("N2", "a line, two equal ends", 2),
        ("CO2", "the same", 2), ("H2O", "bent", 2), ("NH3", "a low pyramid", 3), ("CHCl3", "three chlorines, one hydrogen", 3),
        ("BF3", "a flat triangle", 6), ("CH4", "a tetrahedron", 12), ("SF6", "an octahedron", 24))


@figure("p6-05-symmetry-table", size=(FULL, 3.5), kind="drawing",
        alt="Ten rows with a molecule, its form, its symmetry number and a bar for R ln s: CO 1 and HD 1 with nothing, N2, CO2 "
            "and water 2 with 5.8, ammonia and chloroform 3 with 9.1, BF3 6 with 14.9, methane 12 with 20.7 and SF6 24 with "
            "26.4 joules per kelvin and mole.")
def f(c):
    page(c, FULL, 3.5)
    top = 8.35
    words(c, 1.0, top, "molecule")
    words(c, 2.2, top, "form", pos="right")
    words(c, 7.1, top, "$s$")
    words(c, 7.9, top, r"$R\ln s$ in J/(K mol)", pos="right", color=ENERGY)
    c.segment((0.3, top - 0.33), (13.1, top - 0.33), width=0.7)
    c.segment((7.9, top - 0.33), (7.9, 0.25), width=0.7)
    for i, (g, form, s) in enumerate(ROWS):
        y = top - 0.75 - 0.76 * i
        v = R * log(s)
        words(c, 1.0, y, TEX[g])
        words(c, 2.2, y, form, pos="right", size=SMALL, color=GREY)
        words(c, 7.1, y, str(s))
        if s > 1:
            rect(c, 7.9, y - 0.23, 7.9 + 0.145 * v, y + 0.23, color=ENERGY, fill=ENERGY, k=0.72)
        words(c, 8.05 + 0.145 * v, y, f"{v:.1f}" if s > 1 else "0", pos="right", size=SMALL, color=ENERGY)
