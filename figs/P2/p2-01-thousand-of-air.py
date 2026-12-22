"""P2, Chapter 1, fig:eqp-thousand-of-air. A thousand molecules of dry air, and one of them is not even half CO2."""

import math
import random

from _p2_01 import CO2, OXYGEN

from chb.figlib import FULL, figure, tint

# parts of a thousand in dry air: nitrogen 780.8, oxygen 209.5, argon 9.3, carbon dioxide 0.42
COUNT = {"N2": 781, "O2": 209, "Ar": 9, "CO2": 1}
assert sum(COUNT.values()) == 1000
COLS, ROWS = 50, 20
ALT = ("A thousand dots in 20 rows of 50, mixed: 781 pale ones for nitrogen, 209 red ones for oxygen, 9 dark ones for "
       "argon. One dot is blue in less than half of its area: that is the carbon dioxide.")


@figure("p2-01-thousand-of-air", size=(FULL, 2.5), alt=ALT, kind="particles")
def thousand_of_air(c):
    cells = [(i, j) for j in range(ROWS) for i in range(COLS)]
    mark = (31, 11)
    cells.remove(mark)
    random.Random(11).shuffle(cells)
    step, r = 0.262, 0.1
    kinds = ["O2"] * COUNT["O2"] + ["Ar"] * COUNT["Ar"] + ["N2"] * COUNT["N2"]
    look = {"N2": (tint("ink", 0.88), "muted"), "O2": (tint(OXYGEN, 0.35), OXYGEN), "Ar": ("ink", "ink")}
    for (i, j), s in zip(cells, kinds, strict=True):
        c.circle((step * i, step * j), r, n=12, width=0.3, color=look[s][1], fill=look[s][0])
    x, y = step * mark[0], step * mark[1]
    c.circle((x, y), 0.17, n=24, width=0.9, color=CO2, fill="white")
    turn = [math.radians(90 + 3.6 * 42 * a / 20) for a in range(21)]
    c.path([(x, y), *((x + 0.17 * math.cos(a), y + 0.17 * math.sin(a)) for a in turn)], closed=True, color=None, fill=CO2)
    X = step * COLS + 0.35
    for k, (s, words) in enumerate((("N2", "nitrogen"), ("O2", "oxygen"), ("Ar", "argon"))):
        c.circle((X, 4.6 - 0.6 * k), r, n=12, width=0.3, color=look[s][1], fill=look[s][0])
        c.text((X + 0.25, 4.6 - 0.6 * k), words, pos="right", gap=0)
    c.text((X + 0.25, y), "carbon dioxide", pos="right", gap=0, color=CO2)
    c.arrow((X + 0.15, y), (x + 0.25, y), color=CO2, width=0.9)
