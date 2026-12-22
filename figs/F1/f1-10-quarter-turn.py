"""F1, Chapter 10, fig:wav-quarter-turn. Quarter turns from 1 to i, to minus 1, to minus i and back."""

import math

import numpy as np

from _f1_10 import FIRST, HEAVY, SECOND

from chb.figlib import WIDE, figure


@figure("f1-10-quarter-turn", size=(WIDE, 2.7), kind="drawing",
        alt="A plane with a level number line and an upright axis. Four arrows of the length 1 point to 1, up to i, to minus 1 and down to minus "
            "i. Curved arrows lead from each to the next against the clock, and each is marked times i.")
def quarter_turn(c):
    r = 1.7
    c.path([(-3.6, 0), (3.7, 0)], width=0.6, arrow="->")
    c.path([(0, -2.2), (0, 2.3)], width=0.6, arrow="->", color="muted")
    for x in (-2, 2):
        c.tick((x * r, 0), (0, 1))
        c.text((x * r, 0), str(x).replace("-", "−"), pos="below", gap=4, tick=True)
    for k, (words, pos) in enumerate((("1", "below right"), ("i", "below right"), ("−1", "below left"), ("−i", "above right"))):
        a = k * math.pi / 2
        p = r * np.array([math.cos(a), math.sin(a)])
        c.arrow((0, 0), p, color=FIRST if k % 2 == 0 else SECOND, width=HEAVY)
        c.text(p, words, pos=pos, gap=4, color=FIRST if k % 2 == 0 else SECOND)
        b = np.linspace(a + 0.16, a + math.pi / 2 - 0.16, 24)
        c.path([1.12 * r * np.array([math.cos(x), math.sin(x)]) for x in b], width=0.8, arrow="->")
        m = a + math.pi / 4
        c.text(1.2 * r * np.array([math.cos(m), math.sin(m)]), "× i", pos=("above right", "above left", "below left", "below right")[k], gap=1)
    c.view(-4.0, 4.2, -2.4, 2.5)
