"""P3, Chapter 11, fig:osm-morse. Osmotic pressures of cane sugar at 25 degrees, measured by Morse, and three formulas."""

import math

from _p3_11 import ICE, MORSE, STEAM, SUGAR, dot, draw, graph, lna, page, words

from chb.figlib import WIDE, figure

RT = 0.082057 * 298.15                                       # L atm/mol
OVER = 1354.0                                                # atm, RT divided by the volume of a mole of water


@figure("p3-11-morse-points", size=(WIDE, 3.3), aspect="auto", kind="graph",
        alt="Osmotic pressure in atmospheres at 25 degrees against moles of sugar in a kilogram of water. The dots climb to 27 atmospheres at 1.0. The thin rule c R T reaches 20.3, the formula with the mole fraction 24.2, and the pressures from freezing points go through the dots.")
def morse(c):
    page(c, WIDE, 3.3)
    f = graph(c, (0, 1.05), (0, 30), (1.3, 1.25, 10.2, 7.35), [0, 0.2, 0.4, 0.6, 0.8, 1.0], [0, 5, 10, 15, 20, 25, 30], "moles of sugar in 1 kg of water", r"$\Pi$ in atm at 25 °C", left=0.9)
    rows = [(r["molality"], r["p_25C"]) for r in MORSE["pressure"]]
    thin = [(m, 1000 * m / v * RT) for (m, _), v in zip(rows, MORSE["volume"])]
    part = [(m, -OVER * math.log(1 - m / (m + 55.51))) for m, _ in rows]
    ice = [(m, -OVER * lna(d)) for (m, _), d in zip(rows, MORSE["lowering"])]
    assert round(thin[-1][1], 1) == 20.3 and round(part[-1][1], 1) == 24.2 and round(ice[-1][1], 1) == 27.1 and rows[-1] == (1.0, 27.053)
    draw(c, f, [(0, 0)] + thin, STEAM, 1.6, "dashed")
    draw(c, f, [(0, 0)] + part, "ink", 1.4, "dotted")
    draw(c, f, [(0, 0)] + ice, ICE, 1.6)
    for p in rows:
        dot(c, f(*p), SUGAR, 0.09)
    words(c, *f(0.44, 23.3), "from the freezing point", ICE, size="footnotesize")
    c.segment(tuple(f(0.62, 22.3)), tuple(f(0.76, 20.35)), color="muted", width=0.6)
    words(c, *f(0.24, 14.3), "measured", SUGAR, size="footnotesize")
    c.segment(tuple(f(0.33, 13.4)), tuple(f(0.385, 10.7)), color="muted", width=0.6)
    words(c, *f(0.62, 9.2), "with the mole fraction", pos="right", size="footnotesize")
    c.segment(tuple(f(0.72, 10.1)), tuple(f(0.7, 16.6)), color="muted", width=0.6)
    words(c, *f(0.52, 5.0), r"thin rule $\Pi = cRT$", STEAM, pos="right", size="footnotesize")
    c.segment(tuple(f(0.56, 6.0)), tuple(f(0.5, 10.8)), color="muted", width=0.6)
