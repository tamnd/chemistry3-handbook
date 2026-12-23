"""Q1, Chapter 7, fig:gue-good-energy. One to six bells: the error of the energy and the error of the density at the nucleus."""

from _q1_07 import FULL, INK, SQUARE, SUMS, TOTAL, frame, math, page, text

from chb.figlib import figure

H = 2.9
ENERGY = [100 * float(SUMS[n]["error_hartree"]) / 0.5 for n in range(1, 7)]
DENSITY = [100 * (1 - float(SUMS[n]["density_at_nucleus"])) for n in range(1, 7)]
assert 1300 < ENERGY[0] / ENERGY[5] < 1450 and 12 < DENSITY[0] / DENSITY[5] < 12.5 and round(ENERGY[3], 2) == 0.14 and round(DENSITY[3]) == 16


@figure("q1-07-good-energy-bad-tail", size=(FULL, H), kind="graph",
        alt="Two falling lines on a logarithmic scale of percent, for one to six bells. The error of the energy falls from 15 to 0.011 percent. The error of the density at the nucleus falls only from 76 to 6 percent.")
def errors(c):
    page(c, FULL, H)
    f = frame(c, (0.7, 6.2), (-2, 2), (1.6, 1.1, 9.6, 6.4))
    f.axes("", r"\mathrm{error}\;(\%)", xticks=range(1, 7), yticks=[-2, -1, 0, 1, 2], yticklabels=["0.01", "0.1", "1", "10", "100"], over=0.2)
    text(c, 5.6, 0.3, "number of bells", INK)
    for ys, col, dash, hollow in ((DENSITY, SQUARE, "dashed", True), (ENERGY, TOTAL, "solid", False)):
        c.path([f(n, math.log10(y)) for n, y in enumerate(ys, 1)], color=col, width=1.5, dash=dash)
        for n, y in enumerate(ys, 1):
            c.point(f(n, math.log10(y)), color=col, r=2.8, hollow=hollow)
    text(c, *f(6.15, math.log10(DENSITY[5])), "density at", SQUARE, "right", gap=6)
    text(c, f(6.15, 0)[0], f(6, math.log10(DENSITY[5]))[1] - 0.42, "the nucleus", SQUARE, "right", gap=6)
    text(c, *f(4.2, -0.55), "energy", TOTAL, "right", gap=0)
