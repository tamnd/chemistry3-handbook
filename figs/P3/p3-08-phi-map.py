"""P3, Chapter 8, fig:fug-phi-map. phi of a gas with the acentric factor zero by the equation of Peng and Robinson, in critical units."""

import math

from _p3_08 import WARM, boils, line, page, phi, physics, words

from chb.figlib import FULL, figure

GAS = (100.0, 40.0, 0.0, 0.0)                       # any two critical constants give the same map
LINES = ((0.8, WARM[0]), (0.9, WARM[0]), (1.0, "ink"), (1.1, WARM[1]), (1.2, WARM[1]), (1.4, WARM[2]), (1.7, WARM[3]), (2, WARM[3]), (3, WARM[4]), (5, WARM[4]))


@figure("p3-08-phi-map", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="phi from 0 to 1.2 against the pressure in critical units on a scale of powers, from 0.1 to 10. Ten curves from 0.8 to 5 critical temperatures start near 1. The colder ones "
            "fall steeply; at the critical point phi is 0.64. The line at 2 sinks slowly to 0.86, that at 3 stays at 1 for a long way, and that at 5 climbs to 1.12.")
def chart(c):
    page(c, FULL, 3.6)
    f = physics.Frame(c, (-1, 1), (0, 1.2), box=(1.1, 1.1, 11.4, 8.3))
    ts = (0.1, 0.2, 0.5, 1, 2, 5, 10)
    f.axes("", "", "", "", xticks=[math.log10(t) for t in ts], xticklabels=[f"{t:g}" for t in ts], yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2),
           yticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1.0", "1.2"])
    ends = []
    for t, col in LINES:
        lg = [-1 + k / 60 for k in range(121)]
        if t < 1:
            lg = sorted(lg + [math.log10(boils(GAS, 100 * t)[0] / 40)])
        pts = [(x, phi(GAS, 100 * t, 40 * 10 ** x)) for x in lg]
        line(c, f, pts, col, 1.9 if t == 1 else 1.4)
        ends.append((t, pts[-1][1], col, pts))
    y = 0
    for t, z, col, _ in ends:
        y = max(f(1, z)[1], y + 0.38)
        words(c, 11.55, y, f"{t:g}", col, pos="right")
    words(c, 12.25, 8.8, r"\strut $T/T_\mathrm{c}$", "mutedtext", pos="center")
    low = {t: round(min(v for _, v in p), 2) for t, _, _, p in ends}
    assert low[2] == 0.86 and low[3] == 1.0 and round(ends[-1][1], 2) == 1.12 and round(phi(GAS, 99.99, 40), 2) == 0.64, low
    words(c, 0.1, 8.8, r"$\phi$", "mutedtext", pos="right")
    words(c, 6.2, 0.35, r"pressure in critical units, $p/p_\mathrm{c}$")
