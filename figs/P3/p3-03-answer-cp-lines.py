"""P3, Chapter 3, the answer to exr:tab-cp-lines. The heat capacities and, below them, the heat of the reaction."""

import numpy as np
from _p3_03 import HEAT, NIT, STOCK, page, physics, words

from chb.figlib import FULL, figure

W = 0.85 * FULL


def heat(T):
    """In kJ/mol: -50 at 300 K, and the area between the two lines."""
    return -50 + (-30 * (T - 300) + 0.05 * (T - 300) ** 2) / 1000


@figure("p3-03-answer-cp-lines", size=(W, 3.5), aspect="auto", kind="graph",
        alt="Above, the two lines of heat capacity that cross at 600 K. Below, the heat of the reaction: it falls from minus 50, steepest at 300 K, is flat at 600 K, and climbs back "
            "to minus 50 at 900 K.")
def answer(c):
    page(c, W, 3.5)
    assert abs(heat(600) + 54.5) < 1e-9 and abs(heat(900) + 50) < 1e-9
    f = physics.Frame(c, (250, 950), (30, 125), box=(1.4, 5.0, 11.1, 8.2))
    f.axes("", "", "", "", xticks=(), yticks=())
    c.segment(tuple(f(300, 80)), tuple(f(900, 80)), color=NIT, width=1.6, dash="dashed")
    c.segment(tuple(f(300, 50)), tuple(f(900, 110)), color=HEAT, width=1.8)
    words(c, *f(385, 91), "reactants", NIT)
    words(c, *f(760, 112), "products", HEAT)
    g = physics.Frame(c, (250, 950), (-56, -48), box=(1.4, 1.1, 11.1, 4.2))
    g.axes("", "", "", "", xticks=(300, 600, 900), yticks=(-54, -52, -50, -48))
    c.path([tuple(g(t, heat(t))) for t in np.linspace(300, 900, 90)], color=STOCK, width=2.2)
    c.segment(tuple(g(600, -56)), tuple(f(600, 80)), color="muted", width=0.8, dash="dotted")
    words(c, *g(690, -55.2), "flat here", STOCK)
    words(c, *g(490, -49), "steepest at the start", STOCK, pos="center")
    c.text((0.3, 8.5), r"$C_p$", color="mutedtext", pos="right", gap=0)
    c.text((1.75, 4.55), r"$\Delta H$ \strut in kJ/mol", color="mutedtext", pos="right", gap=0)
    words(c, 6.2, 0.35, "temperature in K")
