"""B1, Chapter 5, fig:fld-slide. Three melting curves with one middle (335 K) and three heats. Still picture of a model to move."""

import numpy as np
from _b1 import PROTEIN, STRUT, page
from _b1_03 import graph
from _b1_05 import share
from chb.figlib import FULL, figure

CURVES = ((200, "#6BA5A5", "dashed"), (400, PROTEIN, "solid"), (600, "#083B3B", "dash dot"))


@figure("b1-05-slide-the-stability", size=(FULL, 3.0), kind="graph",
        alt="Three melting curves that all pass 50 percent at 335 K. The curve for 200 kilojoules per mole is flat, the one for 400 is steeper, and the one for 600 is the steepest.")
def draw(c):
    page(c, FULL, 3.0)
    at = graph(c, 1.4, 1.35, 11.3, 5.4, (295, 375), (0, 100), range(295, 376, 20), range(0, 101, 25), "temperature in K", "open chains, in percent")
    t = np.linspace(295, 375, 401)
    for heat, colour, dash in CURVES:
        assert abs(share(335, heat, 335) - 0.5) < 1e-9
        c.path([at(v, 100 * share(v, heat, 335)) for v in t], color=colour, width=2.0, dash=dash)
    c.circle(at(335, 50), 0.12, n=30, fill="ink", color=None)
    c.text(at(336.5, 47), STRUT + r"all pass here: $T_\mathrm{m} = 335$ K", pos="right", gap=4)
    x, y = at(296, 92)
    for k, (heat, colour, dash) in enumerate(CURVES):
        c.segment((x, y - 0.55 * k), (x + 0.75, y - 0.55 * k), color=colour, width=2.0, dash=dash)
        c.text((x + 0.75, y - 0.55 * k), STRUT + f"{heat} kJ/mol", pos="right", gap=4)
