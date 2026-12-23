"""P3, Chapter 13, fig:sqz-cold-would-be-better. The balance, the speed and what leaves the tube."""

import math

from _p3_13 import ATM, GOLD, LEAF, SKY, dot, lines, page, ph, share, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
def part(t):
    return 1 - math.exp(-math.log(10) * 10 ** ((t - 500) / 50))


TS = [300 + 300 * k / 150 for k in range(151)]
BAL = [100 * share(t + 273.15, 100 * ATM) for t in TS]
OUT = [b * part(t) for t, b in zip(TS, BAL)]
TOP = max(range(151), key=OUT.__getitem__)
assert round(part(450), 2) == 0.21 and abs(OUT[TOP] - 9.45) < 0.02 and abs(TS[TOP] - 504) < 3


@figure("p3-13-cold-would-be-better", size=(FULL, 3.3), kind="graph",
        alt="Three curves against the temperature from 300 to 600 degrees Celsius at 100 atmospheres. The balance falls from "
            "52 to 4.6 percent. The part of the way that the gas makes in the given time is nearly zero in the cold and "
            "nearly one in the hot. Their product has a top of 9.4 percent near 504 degrees.")
def cold_would_be_better(c):
    page(c, FULL, 3.3)
    f = ph.Frame(c, (300, 600), (0, 60), box=(1.6, 1.05, 9.6, 7.4))
    f.axes("t", "\\text{ammonia}", "°C", "percent", xticks=(300, 350, 400, 450, 500, 550, 600), yticks=(0, 10, 20, 30, 40, 50, 60))
    f.curve((TS, BAL), color=SKY, width=1.8)
    f.curve((TS, [50 * part(t) for t in TS]), color=GOLD, width=1.2, dash="dashed")
    c.path([f(TS[0], 0)] + [f(t, y) for t, y in zip(TS, OUT)] + [f(TS[-1], 0)], closed=True, fill=tint(LEAF, 0.8), color=None)
    f.curve((TS, OUT), color=LEAF, width=2.0)
    dot(c, f(TS[TOP], OUT[TOP]), LEAF)
    words(c, f(TS[TOP], OUT[TOP]), "9.4", pos="above", color=LEAF, gap=5)
    words(c, f(335, 44), "balance", pos="right", color=SKY, gap=3)
    lines(c, f(600, 50), ("part of the way", "(top = all of it),", "invented"), color=GOLD, pos="right", gap=5)
    words(c, f(600, OUT[-1]), "leaves the tube", pos="right", color=LEAF, gap=5)
