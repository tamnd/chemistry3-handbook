"""P3, Chapter 3, fig:tab-area. What the reactants and the products of the ammonia reaction cost for one kelvin, and the area between."""

import numpy as np
from _p3_03 import CP, HEAT, NIT, H, ammonia_heat, page, physics, tint, words

from chb.figlib import FULL, figure

A, B = 298.15, 723.15


def reactants(T):
    return CP("N2", T) + 3 * CP("H2", T)


def products(T):
    return 2 * CP("NH3", T)


@figure("p3-03-delta-cp-as-area", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Two curves against temperature. The reactants stay near 116 to 119 J/K, and two moles of ammonia climb from 71 to 98. The area between them from 298 to 723 K "
            "is shaded, 13.9 kJ.")
def area(c):
    page(c, FULL, 3.0)
    T = np.linspace(A, B, 1200)
    gap = np.array([reactants(t) - products(t) for t in T])
    sure = -(ammonia_heat(B) - ammonia_heat(A))
    assert abs(np.trapezoid(gap, T) / 1000 - sure) < 0.12 and round(sure, 1) == 13.9
    f = physics.Frame(c, (250, 850), (0, 140), box=(1.2, 1.1, 12.9, 6.9))
    f.axes("", "", "", "", xticks=(300, 400, 500, 600, 700, 800), yticks=(0, 50, 100))
    c.path([tuple(f(t, reactants(t))) for t in T] + [tuple(f(t, products(t))) for t in T[::-1]], closed=True, fill=tint(HEAT, 0.82), color=None)
    U = np.linspace(A, 800, 300)
    c.path([tuple(f(t, reactants(t))) for t in U], color=NIT, width=2.0)
    c.path([tuple(f(t, products(t))) for t in U], color=HEAT, width=2.0)
    for t in (A, B):
        c.segment(tuple(f(t, 0)), tuple(f(t, reactants(t))), color="muted", width=0.7, dash="dotted")
        words(c, *(f(t, 0) + (0.55, 0.25)), f"{t:.0f} K", "mutedtext", size="footnotesize") if t == B else None
    words(c, *f(500, 130), "warm 1 mol of nitrogen and 3 mol of hydrogen", NIT)
    words(c, *f(560, 68), "warm 2 mol of ammonia", HEAT)
    words(c, *f(470, 99.5), "area $13.9$ kJ")
    c.text((0.1, 7.3), r"\strut J for one kelvin", color="mutedtext", pos="right", gap=0)
    words(c, 7.0, 0.35, "temperature in K")
    assert H("N2", A) == 0
