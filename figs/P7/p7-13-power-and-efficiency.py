"""P7, Chapter 13, fig:pwr-power-and-efficiency. Power of the fuel cell, and what share of the heat of burning becomes work."""

from _p7_13 import CEILING, DOTS, FULL_HEAT, THREE, TWO, curve, graph, measured, page, say

from chb.figlib import FULL, figure

GRID = [0.01 * k for k in range(1, 600)]
TOPS = [max((j * curve(j, n, q), j) for j in GRID if q is None or j < q) for n, q in ((THREE, CEILING), (TWO, None))]
assert [round(j, 1) for _, j in TOPS] == [2.2, 5.0] and [round(p, 2) for p, _ in TOPS] == [1.23, 1.86]
SHARES = [u / FULL_HEAT for _, u in DOTS]
assert round(SHARES[0], 2) == 0.59 and round(SHARES[-1], 2) == 0.42


@figure("p7-13-power-and-efficiency", size=(FULL, 2.9), kind="graph",
        alt="Left: power from 0 to 2 watts for each square centimetre against current density from 0 to 6. Fifteen dots climb to 1.11 at 1.8. After them one thin line turns at 1.23 near 2.2 and falls steeply, and another goes on to a flat top of 1.86 near 5.0. "
            "Right: the efficiency from 0 to 0.8 against the power. The dots fall from 0.59 to 0.42 while the power grows.")
def power(c):
    page(c, FULL, 2.9)
    f = graph(c, (0, 6), (0, 2), (1.2, 1.25, 7.4, 6.4), range(7), (0, 0.5, 1, 1.5, 2), "current density, A/cm²", "power, W/cm²")
    c.curve([f(j, j * curve(j, THREE, CEILING)) for j in [1.8 + 0.002 * k for k in range(304)] if j * curve(j, THREE, CEILING) > 0.45], color="ink", width=0.9)
    c.curve([f(j, j * curve(j, TWO)) for j in [1.8 + 0.02 * k for k in range(209)]], color="ink", width=0.9)
    measured(c, [f(j, j * u) for j, u in DOTS], colour="accent", r=0.08)
    say(c, f(2.45, 0.75), "with a ceiling", gap=3)
    say(c, f(3.3, 1.45), "without one", gap=3)
    g = graph(c, (0, 1.2), (0, 0.8), (9.0, 1.25, 12.9, 6.4), (0, 0.4, 0.8, 1.2), (0, 0.2, 0.4, 0.6, 0.8), "power, W/cm²", "efficiency", xl=["0", "0.4", "0.8", "1.2"], yl=["0", "0.2", "0.4", "0.6", "0.8"])
    measured(c, [g(j * u, s) for (j, u), s in zip(DOTS, SHARES, strict=True)], colour="accent", r=0.08)
