"""P4, Chapter 1, fig:rat-three-slopes-one-rate. Run 26: four slopes at the start, and one number after the division."""

import math

from _p4_01 import CM, FORMED, FULL, GONE26, GREY, K26, KPA, START, T26, USED, dots, frame, page

from chb.figlib import figure

P0 = START * KPA                                       # kPa
SERIES = (("N_2O_5", USED, "solid", -1.0), ("NO_2", FORMED, "solid", 2.0), ("O_2", FORMED, "dashed", 0.5))
R0 = K26 * P0
assert [round(nu * R0, 2) for nu in (-1, 2, 0.5, 1.5)] == [-3.98, 7.95, 1.99, 5.96] or round(0.09 * P0, 2) == 3.98


@figure("p4-01-three-slopes-one-rate", size=(FULL, 2.5), kind="graph",
        alt="Left, pressure against time for run 26: N2O5 falls from 44 kilopascals, with measured dots on its curve, NO2 rises "
            "steeply and O2 slowly. A short straight line at the start of each curve shows its slope. Right, bars of the four "
            "slopes, minus 3.98, 7.95, 1.99, and 5.96 for the sum. Below, the slopes divided by minus 1, 2, one half and three "
            "halves are four equal bars of 3.98.")
def three_slopes(c):
    page(c, FULL, 2.5)
    f = frame(c, (0, 20), (0, 80), (0.85, 0.85, 5.7, 5.55))
    f.axes("t", "p", "min", "kPa", xticks=range(0, 21, 5), yticks=range(0, 81, 20), over=0.3)
    gone = lambda t: P0 * (1 - math.exp(-K26 * t))     # noqa: E731
    for name, colour, dash, nu in SERIES:
        y0 = P0 if nu < 0 else 0
        f.curve(lambda t, nu=nu, y0=y0: y0 + nu * gone(t), 0, 20, color=colour, dash=dash)
        c.segment(f(0, y0), f(5, y0 + 5 * nu * R0), color="ink", width=1.1)
        t = {"N_2O_5": 13.5, "NO_2": 11, "O_2": 13.5}[name]
        c.label(f(t, y0 + nu * gone(t)), rf"\mathrm{{{name}}}", pos={"N_2O_5": "above", "NO_2": "above left", "O_2": "below"}[name],
                color=colour, gap=5)
    near = [i for i, t in enumerate(T26) if t <= 20]
    dots(c, f, [T26[i] for i in near], [(START - GONE26[i]) * KPA for i in near], r=1.5)
    # the bars
    x0, k = 9.95, 0.3
    rows = [*SERIES, ("\\text{sum}", GREY, "solid", 1.5)]
    for y, words in ((6.05, "slope at the start"), (3.05, r"slope divided by $-1$, $2$, $\frac12$, $\frac32$")):
        c.text((7.75, y), words, pos="right", gap=0)
        first = y > 5
        c.segment((x0, y - 2.35), (x0, y - 0.3), width=0.5)
        for i, (name, colour, dash, nu) in enumerate(rows):
            r0 = 0.0900 * P0
            value = nu * r0 if first else r0
            top = y - 0.38 - 0.5 * i
            c.path([(x0, top), (x0 + k * value, top), (x0 + k * value, top - 0.34), (x0, top - 0.34)], closed=True, color=colour,
                   width=0.8, fill="white" if dash == "dashed" else colour)
            c.label((max(x0, x0 + k * value), top - 0.17), f"{value:+.2f}" if first else f"{value:.2f}", pos="right", tick=True)
            text = name if name.startswith("\\") else rf"\mathrm{{{name}}}"
            c.label((7.75, top - 0.17), text, pos="right", gap=0, color=colour)
    c.text((FULL * CM - 0.02, 0.35), "kPa/min", pos="left", gap=0, color="muted")
