"""F7, Chapter 13, fig:wlp-points. The waves of three rows with 144 pieces added in each direction."""

import math
import random

import numpy as np
from _f7_13 import GOLD, RIGHT, SAME, TURN, page, places, row

from chb.figlib import FULL, figure


@figure("f7-13-points-from-a-row", size=(FULL, 3.4), kind="graph",
        alt="Three graphs under each other with the direction to the right and the strength upward. A row with a step gives a few sharp points at equal distances. A row with the pieces mixed by chance gives a low ragged line after the middle. The row with the rule of L and S gives sharp points too, at other places, with weaker ones between them.")
def f(c):
    page(c, FULL, 3.4)
    word = row(10)
    assert len(word) == 144 and word.count("L") == 89
    mean = (89 * GOLD + 55) / 144
    mixed = list(word)
    random.Random(13).shuffle(mixed)
    rows = (("with a step", [mean * i for i in range(145)], RIGHT), ("mixed by chance", places("".join(mixed)), SAME), ("with the rule", places(word), TURN))
    q = np.linspace(-2.4, 2.4, 2401) / mean
    top = []
    for k, (words, at, color) in enumerate(rows):
        y0 = 6.15 - 2.6 * k
        f = np.abs(np.exp(2j * np.pi * np.outer(q, at)).sum(axis=1)) ** 2 / len(at) ** 2
        assert abs(f.max() - 1) < 1e-9
        away = f[np.abs(q * mean) > 0.05]
        top.append(away.max())
        pts = [(0.9 + 12.1 * (i / 2400), y0 + 1.75 * float(v)) for i, v in enumerate(f)]
        keep = [p for i, p in enumerate(pts) if i % 6 == 0 or p[1] > y0 + 0.02]
        c.path([(0.9, y0), *keep, (13.0, y0)], color=color, width=1.1)
        c.segment((0.9, y0), (13.0, y0), color="ink", width=0.8)
        c.text((0.95, y0 + 2.0), words, size="small", pos="right", color=color)
    assert top[0] > 0.99 and top[1] < 0.35 and top[2] > 0.6
    c.text((6.95, 0.45), "direction, from the left to the right of the middle", size="small")
