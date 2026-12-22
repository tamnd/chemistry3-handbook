"""P2, Chapter 5, fig:far-k-scale. Constants of twelve reactions at 25 °C on one scale of powers of ten."""

import math

from _p2_05 import ACID, AMMONIA, FLAME, IODIDE, IONS, LIME, MORE_O, OZONE, SHIFT, SPLIT, VAPOUR, constant

from chb.figlib import FULL, figure

ROWS = ((r"\mathrm{3\,O_2 \rightleftharpoons 2\,O_3}", constant(OZONE)),
        (r"\mathrm{CaCO_3 \rightleftharpoons CaO + CO_2}", constant(LIME)),
        (r"\mathrm{H_2O \rightleftharpoons H^+ + OH^-}", constant(IONS)),
        (r"\mathrm{CH_3COOH \rightleftharpoons CH_3COO^- + H^+}", constant(ACID)),
        (r"\mathrm{H_2O(l) \rightleftharpoons H_2O(g)}", constant(VAPOUR)),
        (r"\mathrm{N_2O_4 \rightleftharpoons 2\,NO_2}", constant(SPLIT)),
        (r"\mathrm{acid + alcohol \rightleftharpoons ester + water}", 4.0),
        (r"\mathrm{H_2 + I_2(g) \rightleftharpoons 2\,HI}", constant(IODIDE)),
        (r"\mathrm{CO + H_2O(g) \rightleftharpoons CO_2 + H_2}", constant(SHIFT)),
        (r"\mathrm{N_2 + 3\,H_2 \rightleftharpoons 2\,NH_3}", constant(AMMONIA)),
        (r"\mathrm{2\,NO + O_2 \rightleftharpoons 2\,NO_2}", constant(MORE_O)),
        (r"\mathrm{2\,H_2 + O_2 \rightleftharpoons 2\,H_2O(l)}", constant(FLAME)))
assert [f"{k:.1e}" for _n, k in ROWS] == ["6.6e-58", "1.4e-23", "1.0e-14", "1.8e-05", "3.2e-02", "1.5e-01", "4.0e+00", "6.2e+02",
                                          "1.0e+05", "5.8e+05", "2.3e+12", "1.2e+83"]
E10 = [math.log10(k) for _n, k in ROWS]


@figure("p2-05-k-scale", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="A scale from 10 to the minus 60 to 10 to the 90 and twelve bars that start at 1. Ozone from oxygen goes left to 10 to "
            "the minus 57, limestone to minus 23, the ions of water to minus 14, ethanoic acid to minus 5. Four reactions lie near "
            "1. To the right go the reaction of CO with water and ammonia, to 10 to the 5 and 6, NO2 to 12, and water from hydrogen "
            "and oxygen to 83.")
def k_scale(c):
    n = len(ROWS)
    c.view(-165, 100, -1.6, n + 0.3)
    for e in range(-60, 91, 30):
        c.segment((e, 0), (e, n), color="muted", width=0.5 if e else 1.0)
        c.label((e, 0), f"10^{{{e}}}" if e else "1", pos="below", gap=5)
    for i, ((name, _k), e) in enumerate(zip(ROWS, E10, strict=True)):
        y = n - 0.5 - i
        c.segment((0, y), (e, y), color="#C2681C" if e < 0 else "accent", width=5)
        if abs(e) < 2:
            c.point((e, y), r=2)
        c.label((-64, y), name, pos="left", gap=0)
