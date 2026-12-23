"""S15, Chapter 7, fig:run-misconception-smaller-mass. One gram of carbon and one gram of oxygen: equal masses, eight particles beside three."""

from _s15 import STRUT, page, pocket_scale, runs_out
from _s15_06 import group, mol
from _s15_07 import MASS

from chb.figlib import FULL, figure

assert round(3 * MASS["O2"] / MASS["C"], 1) == 8.0      # in equal masses 8 atoms of C stand beside 3 molecules of O2
assert f"{1 / MASS['C']:.3f} {1 / MASS['O2']:.3f}" == "0.083 0.031"


@figure("s15-07-misconception-smaller-mass", size=(FULL, 2.1), kind="drawing",
        alt="Left: a scale with 1.0 g of C, and above it eight atoms of carbon. Right: a scale with 1.0 g of O2, and above it three molecules of O2 with a dashed border.")
def f(c):
    page(c, FULL, 2.1)
    for x, n in ((3.3, "C"), (10.1, "O2")):
        c.rounded_rect(x - 2.7, 2.35, x + 2.7, 5.15, 0.12, color="muted", width=0.8, fill="white")
        pocket_scale(c, x, 0.95, "1.0 g", 3.0)
        c.path([(x - 1.0, 1.75), (x - 2.7, 2.35), (x + 2.7, 2.35), (x + 1.0, 1.75)], width=0.5, color="muted")
        if n == "C":
            for k in range(8):
                mol(c, x - 1.65 + 1.1 * (k % 4), 4.25 - 1.05 * (k // 4), "C", 0.36)
        else:
            group(c, x, 3.75, "O2", 3, 0.36, 3, 0.25)
            runs_out(c, x - 2.35, 3.05, x + 2.35, 4.45)
    c.text((3.3, 0.45), STRUT + "0.083 mol of C")
    c.text((10.1, 0.45), STRUT + r"0.031 mol of O$_2$")
