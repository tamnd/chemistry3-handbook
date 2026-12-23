"""P3, Chapter 13, fig:sqz-enthalpy-that-fits. The misses of the 28 points with the heat of the table."""

from _p3_13 import GOLD, LEAF, ROSE, SKY, dot, misses, page, ph, points, words

from chb.figlib import FULL, figure

COLOURS = "real"
REAL = misses()
MEAN = sum(REAL) / len(REAL)
assert len(REAL) == 28 and min(REAL) > 0 and round(MEAN, 1) == 5.0
INK = {10: SKY, 30: LEAF, 50: GOLD, 100: ROSE}
STEP = {10: -4.5, 30: -1.5, 50: 1.5, 100: 4.5}


@figure("p3-13-enthalpy-that-fits", size=(FULL, 3.4), kind="graph",
        alt="The computed share divided by the measured one, less one, in percent, against the temperature from 325 to 500 "
            "degrees Celsius. Twenty-eight dots in four colours for the four pressures. All dots lie over the line at zero, "
            "most of them between 2 and 8 percent.")
def enthalpy_that_fits(c):
    page(c, FULL, 3.4)
    f = ph.Frame(c, (315, 510), (-4, 10), box=(1.8, 1.05, 10.6, 7.6))
    f.axes("t", "\\text{miss}", "°C", "percent", xticks=(325, 350, 375, 400, 425, 450, 475, 500), yticks=(-4, -2, 0, 2, 4, 6, 8, 10), yticklabels=("−4", "−2", "0", "2", "4", "6", "8", "10"))
    c.segment(f(315, 0), f(510, 0), width=1.2)
    c.segment(f(315, MEAN), f(510, MEAN), color="muted", width=0.9, dash="dashed")
    words(c, f(510, MEAN), "mean", pos="right", color="mutedtext", gap=5)
    words(c, f(510, 0), "a hit", pos="right", gap=5)
    for (t, p, y), m in zip(points(), REAL):
        dot(c, f(t + STEP[p], m), INK[p], r=0.1)
    for k, (p, colour) in enumerate(INK.items()):
        dot(c, f(340 + 42 * k, -2.9), colour, r=0.1)
        words(c, f(340 + 42 * k, -2.9), f"{p} atm", pos="right", color=colour, gap=5)
