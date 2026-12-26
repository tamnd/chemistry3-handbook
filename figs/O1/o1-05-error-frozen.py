"""O1, Chapter 5, fig:trn-frozen. One drawing of hexane, and ten molecules of hexane at one moment. Simulated with a fixed seed."""

import copy
import numpy as np
from _o1_05 import SHARE, carbons, page, words

from chb.figlib import FULL, figure

H = 2.1
DRAW = np.random.default_rng(12)
TURNS = DRAW.choice([180, 60, -60], size=(10, 3), p=SHARE)
STRAIGHT = sum(bool((t == 180).all()) for t in TURNS)
assert 2 <= STRAIGHT <= 4                          # 0.698 cubed is 34 percent


def flat(turns, turn):
    p = carbons(turns)
    p = p - p.mean(0)
    axes = np.linalg.svd(p)[2]
    q = p @ axes[:2].T
    a = np.radians(turn)
    return q @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])


@figure("o1-05-error-frozen", size=(FULL, H), aspect="auto", kind="drawing",
        alt="On the left the usual zigzag drawing of hexane. On the right ten chains of six carbon atoms: "
            f"{STRAIGHT} are stretched and {10 - STRAIGHT} are bent in different ways.")
def frozen(c):
    draw = copy.deepcopy(DRAW) # each language gets the same picture
    page(c, FULL, H)
    c.path([(1.9, 3.1) + 0.5 * q for q in flat((180, 180, 180), 0)], color="ink", width=1.4)
    words(c, 1.9, 0.45, "the drawing")
    c.segment((4.1, 0.9), (4.1, 5.0), color="muted", width=0.7)
    for k, t in enumerate(TURNS):
        o = np.array([5.35 + 1.78 * (k % 5), 4.05 - 1.75 * (k // 5)])
        c.path([o + 0.29 * q for q in flat(t, float(draw.uniform(-40, 40)))], color="ink", width=1.2)
    words(c, 8.9, 0.45, "ten molecules at one moment")
