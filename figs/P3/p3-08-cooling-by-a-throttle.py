"""P3, Chapter 8, fig:fug-throttle. The fall of the temperature for each bar behind a valve, near 1 bar."""

import math

from _p3_08 import COL, LOW, TEX, crossing, line, page, physics, words, dot

from chb.figlib import FULL, figure


@figure("p3-08-cooling-by-a-throttle", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Cooling in K for each bar against temperature on a scale of powers. Each line falls and crosses zero once: helium at 45 K, hydrogen at 201 K and nitrogen at 607 K. Carbon "
            "dioxide falls to 0.1 at 800 K and stays above zero. At 298 K nitrogen has 0.22, hydrogen and helium lie below zero.")
def throttle(c):
    page(c, FULL, 3.3)
    f = physics.Frame(c, (math.log10(15), 3), (-0.15, 0.6), box=(1.2, 1.1, 12.2, 7.3))
    ts = (20, 50, 100, 200, 500, 1000)
    f.axes("", "", "", "", xticks=[math.log10(t) for t in ts], xticklabels=[str(t) for t in ts], yticks=(-0.1, 0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6),
           yticklabels=["$-0.1$", "0", "0.1", "0.2", "0.3", "0.4", "0.5", "0.6"])
    c.segment(tuple(f(math.log10(15), 0)), tuple(f(3, 0)), color="ink", width=1.0)
    for g in ("He", "H2", "N2", "CO2"):
        line(c, f, [(math.log10(T), j) for T, _, j in LOW[g] if T >= 15], COL[g], 1.8)
        for T in crossing(LOW[g], 2):
            q = f(math.log10(T), 0)
            dot(c, q, COL[g], 0.09)
            words(c, q[0] + 0.1, q[1] + 0.3, f"{T:.0f} K", COL[g], pos="right")
    x = f(math.log10(298.15), 0)[0]
    c.segment((x, 1.1), (x, 7.3), color="ink", width=0.8, dash="dashed")
    words(c, x - 0.12, 7.0, "25 °C", pos="left")
    for g, T, y in (("He", 22, 0.16), ("H2", 88, 0.33), ("N2", 225, 0.42), ("CO2", 470, 0.47)):
        words(c, *f(math.log10(T), y), TEX[g], COL[g], pos="right")
    words(c, 0.1, 7.8, "cooling in K for each bar", "mutedtext", pos="right")
    words(c, 6.7, 0.35, "temperature in K")
