"""P3, Chapter 8, fig:fug-boyle-table. The Boyle temperature of four gases: a/(Rb) of van der Waals and the measured one."""

import math

from _p3_08 import CRITICAL, HEAT, LOW, TEX, WORK, crossing, dot, page, words

from chb.figlib import FULL, figure

GASES = ("He", "H2", "N2", "CO2")
W = 0.95 * FULL


@figure("p3-08-boyle-temperatures", size=(W, 2.5), aspect="auto", kind="graph",
        alt="Four rows on a temperature scale of powers. Helium: van der Waals 17.5 K, measured 23.6 K. Hydrogen: 112 and 107 K. Nitrogen: 426 and 325 K. Carbon dioxide: 1026 and "
            "718 K. A line marks 298 K, between hydrogen and nitrogen.")
def boyle(c):
    page(c, W, 2.5)
    x0, x1, y0 = 1.3, 12.2, 1.15
    def X(T):
        return x0 + (x1 - x0) * math.log(T / 10) / math.log(150)
    c.arrow((x0, y0), (x1 + 0.35, y0), color="ink", width=0.8)
    for T in (10, 20, 50, 100, 200, 500, 1000):
        c.segment((X(T), y0), (X(T), y0 - 0.1), color="ink", width=0.8)
        c.segment((X(T), y0), (X(T), 5.2), color="light", width=0.6)
        c.text((X(T), y0 - 0.33), f"{T}", pos="center", gap=0)
    c.segment((X(298.15), y0), (X(298.15), 5.35), color="ink", width=1.1, dash="dashed")
    words(c, X(298.15), 5.65, "298 K")
    want = {"He": (17.5, 23.6), "H2": (112, 107), "N2": (426, 325), "CO2": (1026, 718)}
    for k, g in enumerate(GASES):
        y = 4.6 - 0.95 * k
        tc = CRITICAL[g][0]
        a, b = 27 / 8 * tc, crossing(LOW[g], 1)[0]
        n = 1 if g == "He" else 0
        assert (round(a, n), round(b, n)) == want[g], (a, b)
        words(c, 0.55, y, TEX[g])
        c.segment((X(a), y), (X(b), y), color="muted", width=1.2)
        dot(c, (X(a), y), HEAT, 0.13, hollow=True)
        dot(c, (X(b), y), WORK, 0.13)
        lo, hi = ((a, HEAT), (b, WORK)) if a < b else ((b, WORK), (a, HEAT))
        words(c, X(lo[0]) - 0.25, y, f"${lo[0]:.{n}f}$", lo[1], pos="left")
        words(c, X(hi[0]) + 0.25, y, f"${hi[0]:.{n}f}$", hi[1], pos="right")
    dot(c, (1.55, 5.65), HEAT, 0.13, hollow=True)
    words(c, 1.8, 5.65, "van der Waals", HEAT, pos="right")
    dot(c, (4.75, 5.65), WORK, 0.13)
    words(c, 5.0, 5.65, "measured", WORK, pos="right")
    words(c, 6.7, 0.3, "Boyle temperature in K")
