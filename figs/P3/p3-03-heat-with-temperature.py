"""P3, Chapter 3, fig:tab-with-temperature, the still picture of interactive/p3-heat-and-temperature."""

import numpy as np
from _p3_03 import CP, HEAT, STOCK, ammonia_heat, page, physics, words

from chb.figlib import FULL, figure

D0 = (2 * CP("NH3", 298.15) - CP("N2", 298.15) - 3 * CP("H2", 298.15)) / 1000


def simple(T):
    return 2 * -45.898 + D0 * (T - 298.15)


@figure("p3-03-heat-with-temperature", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The heat of the ammonia reaction against temperature. The full line falls from minus 91.8 at 298 K to minus 105.7 at 723 K and bends. The dashed straight "
            "line falls to minus 110.6 at 723 K.")
def heat(c):
    page(c, FULL, 3.0)
    assert round(ammonia_heat(723.15), 1) == -105.7 and round(simple(723.15), 1) == -110.6
    f = physics.Frame(c, (280, 820), (-116, -90), box=(1.4, 1.1, 12.9, 6.9))
    f.axes("", "", "", "", xticks=(300, 400, 500, 600, 700, 800), yticks=(-115, -110, -105, -100, -95, -90))
    T = np.linspace(298.15, 800, 200)
    c.path([tuple(f(t, simple(t))) for t in T], color=STOCK, width=1.5, dash="dashed")
    c.path([tuple(f(t, ammonia_heat(t))) for t in T], color=HEAT, width=2.2)
    p, q = f(723.15, ammonia_heat(723.15)), f(723.15, simple(723.15))
    c.segment(tuple(f(723.15, -116)), tuple(p), color="muted", width=0.8, dash="dotted")
    for r, col, v in ((p, HEAT, "$-105.7$"), (q, STOCK, "$-110.6$")):
        c.circle(tuple(r), 0.11, n=24, fill=col, color="ink", width=0.7)
        words(c, r[0] + 0.15, r[1] + 0.32, v, col, pos="right")
    words(c, *f(660, -98.8), "from the tables", HEAT)
    words(c, *f(505, -108.3), r"$\Delta C_p$ of 298 K for the whole way", STOCK)
    c.text((0.1, 7.3), r"$\Delta H$\strut{} of $\mathrm{N_2 + 3\,H_2 \rightarrow 2\,NH_3}$ in kJ/mol", color="mutedtext", pos="right", gap=0)
    words(c, 7.1, 0.35, "temperature in K")
