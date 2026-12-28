"""T2, Chapter 5, fig:cnv-count-and-divide. Seven quantities with the powers of their units, and three products without a unit."""

from _t2 import GREY, HEAT, RIGHT, words
from _t2_05 import BACK, page, rect, tint

from chb.figlib import FULL, figure

UNITS = ("kg", "m", "s", "K")
ROWS = {"h": (1, 0, -3, -1), "u": (0, 1, -1, 0), "rho": (1, -3, 0, 0), "eta": (1, -1, -1, 0), "d": (0, 1, 0, 0), "cp": (0, 2, -2, -1), "lam": (1, 1, -3, -1)}
NAMES = {"h": (r"$h$", "coefficient"), "u": (r"$\bar u$", "mean speed"), "rho": (r"$\rho$", "density"), "eta": (r"$\eta$", "viscosity"), "d": (r"$d$", "width"),
         "cp": (r"$c_p$", "heat capacity"), "lam": (r"$\lambda$", "conductivity")}
NUMBERS = ((r"$\mathrm{Re} = \rho\bar ud/\eta$", {"rho": 1, "u": 1, "d": 1, "eta": -1}), (r"$\mathrm{Pr} = \eta c_p/\lambda$", {"eta": 1, "cp": 1, "lam": -1}),
           (r"$\mathrm{Nu} = hd/\lambda$", {"h": 1, "d": 1, "lam": -1}))
assert all(sum(p * ROWS[q][i] for q, p in parts.items()) == 0 for _, parts in NUMBERS for i in range(4))


@figure("t2-05-count-and-divide", size=(FULL, 3.4), kind="graph",
        alt="A table with seven rows for seven quantities and four columns for kilogram, metre, second and kelvin, filled with small "
            "whole numbers. Below a line stand the products Re, Pr and Nu, and all their cells are zero.")
def views(c):
    page(c, FULL, 3.4)
    x0, dx, top, dy = 6.3, 1.25, 7.55, 0.56
    words(c, x0 + 1.5 * dx, 8.38, "powers of the units")
    for i, u in enumerate(UNITS):
        words(c, x0 + dx * i, 7.95, u, colour="mutedtext")
    for r, (q, powers) in enumerate(ROWS.items()):
        y = top - 0.1 - dy * r
        words(c, 2.0, y, NAMES[q][0], pos="right")
        words(c, 2.7, y, NAMES[q][1], pos="right")
        for i, p in enumerate(powers):
            if p:
                rect(c, x0 + dx * i - 0.55, y - 0.24, x0 + dx * i + 0.55, y + 0.24, colour=None, fill=HEAT if p < 0 else RIGHT, k=0.8, width=0, layer=BACK)
            words(c, x0 + dx * i, y, f"${p}$", colour="ink" if p else tint(GREY, 0.4))
    line = top - 0.1 - dy * 7 + 0.18
    c.segment((1.7, line), (x0 + 3 * dx + 0.6, line), color="ink", width=1.2)
    for r, (name, _) in enumerate(NUMBERS):
        y = line - 0.42 - 0.62 * r
        words(c, 2.0, y, name, pos="right")
        for i in range(4):
            words(c, x0 + dx * i, y, "$0$", colour=RIGHT)
    words(c, 12.0, top - 0.1 - 3 * dy, ["7 quantities", "4 units"])
    words(c, 12.0, line - 1.0, ["7 − 4 = 3", "pure numbers"], colour=RIGHT)
