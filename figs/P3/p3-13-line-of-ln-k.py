"""P3, Chapter 13, fig:sqz-line-of-ln-k. The curve and the straight line from 25 °C."""

import math

from _p3_13 import GOLD, HOT, LEAF, T25, K_flat, dot, lnK, page, ph, words

from chb.figlib import FULL, figure

COLOURS = "real"
GRID = [298.15 + k * (800 - 298.15) / 200 for k in range(201)]
GAP = math.log(K_flat(HOT)) - lnK(HOT)
assert round(GAP, 2) == 1.36 or round(GAP, 2) == 1.37


@figure("p3-13-line-of-ln-k", size=(FULL, 3.4), kind="graph",
        alt="The logarithm of K against 1000 over T. A curve with the heat of each temperature and a straight line that "
            "touches it at 25 degrees Celsius. They part slowly towards the hot side. At 450 degrees the curve is at minus "
            "9.9 and the line at minus 8.6.")
def line_of_ln_k(c):
    page(c, FULL, 3.4)
    f = ph.Frame(c, (1.2, 3.6), (-13, 15), box=(1.6, 1.05, 12.6, 7.6))
    f.axes("1000/T", "\\ln K", "K^{-1}", "", xticks=(1.5, 2.0, 2.5, 3.0, 3.5), yticks=(-10, -5, 0, 5, 10, 15), yticklabels=("−10", "−5", "0", "5", "10", "15"))
    c.segment(f(1.2, 0), f(3.6, 0), width=0.7)
    f.curve(([1000 / T for T in GRID], [lnK(T) for T in GRID]), color=LEAF, width=2.0)
    f.curve(([1000 / T for T in GRID], [math.log(K_flat(T)) for T in GRID]), color=GOLD, width=1.4, dash="dashed")
    u = 1000 / HOT
    c.segment(f(u, -13), f(u, math.log(K_flat(HOT))), color="muted", width=0.8)
    dot(c, f(u, lnK(HOT)), LEAF)
    dot(c, f(u, math.log(K_flat(HOT))), GOLD)
    dot(c, f(1000 / T25, lnK(T25)))
    words(c, f(1000 / T25, lnK(T25)), "start: 25 °C", pos="left", gap=8)
    c.text(f(u, math.log(K_flat(HOT))), "$-8.56$", pos="above", color=GOLD, gap=7)
    c.text(f(1.42, -10.4), "$-9.92$", pos="right", color=LEAF, gap=0)
    for y, t, colour, how in ((-4, "the heat of 25 °C", GOLD, "dashed"), (-6.4, "the heat of each temperature", LEAF, "solid")):
        c.segment(f(2.12, y), f(2.32, y), color=colour, width=1.8, dash=how)
        words(c, f(2.36, y), t, pos="right", color=colour, gap=0)
    words(c, f(u, -12), "450 °C", pos="right", gap=4, color="mutedtext")
