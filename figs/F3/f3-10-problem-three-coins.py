"""F3, Chapter 10, fig:odd-problem-three-coins. The bell of 2000 coins and the three that the paper calls outliers."""

import math

from _f3_10 import FAR, READ, near, tint

from chb.figlib import FULL, figure

MEAN, S = 7.5212, 0.0344
COINS = (7.201, 7.656, 7.752)


@figure("f3-10-problem-three-coins", size=(FULL, 1.9), kind="graph", aspect="auto",
        alt="A line of masses from 7.15 to 7.80 grams. A narrow bell stands around 7.52 grams. Three rings mark single coins at 7.201, 7.656 and "
            "7.752 grams. The first and the last are far from the bell, the second is at its foot.")
def three_coins(c):
    assert [round((x - MEAN) / S, 1) for x in COINS] == [-9.3, 3.9, 6.7] and near(MEAN, 7.52, 2)
    top = [(MEAN + S * z / 20, math.exp(-(z / 20) ** 2 / 2)) for z in range(-80, 81)]
    c.polygon([(top[0][0], 0), *top, (top[-1][0], 0)], fill=tint(READ, 0.7), color=READ, width=0.8)
    c.segment((7.15, 0), (7.80, 0), width=0.6)
    for k in range(7):
        t = 7.2 + 0.1 * k
        c.tick((t, 0))
        c.label((t, 0), f"{t:.1f}", pos="below", size="footnotesize", tick=True)
    for x in COINS:
        c.point((x, 0.06), color=FAR, hollow=True, r=3.2)
        c.label((x, 0.12), f"{x:.3f}", pos="above", color=FAR, gap=4)
    c.text((7.475, -0.36), "mass of a coin, in g", pos="center", gap=0)
