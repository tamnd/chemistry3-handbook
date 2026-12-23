"""A1, Chapter 6, fig:act-ladder. The mean activity coefficient of three salts against the concentration, without names."""

import math

from _a1_06 import ONE, STRUT, THREE, TWO, W, page, step

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def mean(k, conc):
    """The mean coefficient of a salt of an ion with k charges and k ions with one charge, by the rule of Davies."""
    return 10 ** (-k * step(conc * (k * k + k) / 2))


assert [round(mean(k, 0.01), 3) for k in (1, 2, 3)] == [0.902, 0.723, 0.533] and [round(mean(k, 0.001), 3) for k in (1, 2, 3)] == [0.965, 0.887, 0.782]


@figure("a1-06-problem-ladder-of-salts", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Three curves a, b and c against the concentration from 0.001 to 0.1 mol/L on an axis with factors of ten. At 0.01 mol/L they stand at 0.90, 0.72 and 0.53, at 0.001 mol/L at 0.97, 0.89 and "
            "0.78.")
def ladder(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (-3, -1), (0.3, 1), box=(1.4, 1.15, W - 1.2, 6.3))
    f.axes("", "", xticks=(-3, -2.5, -2, -1.5, -1), xticklabels=("0.001", "0.003", "0.01", "0.03", "0.1"), yticks=[0.3 + 0.1 * k for k in range(8)],
           yticklabels=[f"{0.3 + 0.1 * k:.1f}" for k in range(8)], grid=True)
    c.text((6.8, 0.3), STRUT + "concentration of the salt in mol/L", color="mutedtext")
    c.text((1.4, 6.75), r"$\gamma_\pm$", pos="right", gap=0)
    for k, ink, name in ((1, ONE, "a"), (2, TWO, "b"), (3, THREE, "c")):
        c.path([f(-3 + j / 50, mean(k, 10 ** (-3 + j / 50))) for j in range(101)], color=ink, width=1.6)
        for x in (-3, -2):
            c.circle(f(x, mean(k, 10 ** x)), 0.09, n=18, fill=ink, color="white", width=0.5)
        c.text(f(-1, mean(k, 0.1)), STRUT + name, pos="right", color=ink)
    assert math.isclose(10 ** -2, 0.01)
