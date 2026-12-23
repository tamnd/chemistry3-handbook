"""P3, Chapter 3, fig:tab-check-way. The heat capacities of two invented reactions."""

import numpy as np
from _p3_03 import HEAT, NIT, STOCK, page, physics, words

from chb.figlib import FULL, figure

CURVES = {"A": (lambda t: 60 + 6 * t, lambda t: 85 + 16 * t - 3 * t * t), "B": (lambda t: 100 + 10 * t, lambda t: 62 + 12 * t)}


@figure("p3-03-check-which-way-it-moves", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Two graphs of heat capacity against temperature. In A the full line of the products is above the dashed line of the reactants. In B it is below.")
def which(c):
    page(c, FULL, 2.5)
    t = np.linspace(0, 2, 60)
    for x0, name in ((0.9, "A"), (7.7, "B")):
        f = physics.Frame(c, (0, 2.1), (40, 135), box=(x0, 1.0, x0 + 5.4, 5.4))
        f.axes("", "", "", "", xticks=(), yticks=())
        r, p = CURVES[name]
        assert all((p(u) > r(u)) == (name == "A") for u in t)
        c.path([tuple(f(u, r(u))) for u in t], color=NIT, width=1.8, dash="dashed")
        c.path([tuple(f(u, p(u))) for u in t], color=HEAT, width=2.2)
        words(c, *(f(1.0, r(1.0)) + (0, -0.35 if name == "A" else 0.4)), "reactants", NIT)
        words(c, *(f(1.0, p(1.0)) + (0, 0.42 if name == "A" else -0.38)), "products", HEAT)
        words(c, x0 + 0.4, 5.1, name, STOCK, size="large")
        c.text((x0 - 0.3, 5.85), r"$C_p$", color="mutedtext", pos="right", gap=0)
        words(c, x0 + 4.4, 0.55, "temperature", "mutedtext")
