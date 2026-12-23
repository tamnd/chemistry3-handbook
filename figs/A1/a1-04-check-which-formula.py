"""A1, Chapter 4, fig:spc-check-formula. Four solutions on the map of the constant and the concentration."""

from _a1_04 import ANALYTE, STRUT, error_map, page, solve

from chb.figlib import FULL, figure

POINTS = (("A", 1, 4.8), ("B", 3, 3.1), ("C", 6, 9.2), ("D", 2, 9.2))
WRONG_BY = [solve([((k,), 10.0 ** -x, 0)]) - (k + x) / 2 for _, x, k in POINTS]
assert abs(WRONG_BY[0]) < 0.05 and abs(WRONG_BY[3]) < 0.05 and WRONG_BY[1] > 0.1 and WRONG_BY[2] < -0.5


@figure("a1-04-check-which-formula", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The map with the green triangle. Point A: 0.1 mol/L, pKa 4.8, inside. Point B: 10^-3 mol/L, pKa 3.1, below the triangle. Point C: 10^-6 mol/L, pKa 9.2, above "
            "it at the right. Point D: 0.01 mol/L, pKa 9.2, inside.")
def field(c):
    page(c, FULL, 2.7)
    f = error_map(c, (2.7, 1.2, 10.7, 5.95))
    for name, x, k in POINTS:
        c.circle(f(x, k), 0.13, n=24, fill=ANALYTE, color="white", width=0.8)
        c.text((f(x, k)[0] + 0.3, f(x, k)[1] + 0.05), STRUT + name, pos="right", size="large")
