"""O1, Chapter 12, fig:rad-check-weakest. A check question: the weakest C-H bond of four molecules."""

import math

import numpy as np
from _o1_12 import page, put, skeletal, words

from chb.figlib import FULL, figure

H = 1.75
FOUR = [("pentane", {"a": 1, "b": 2, "c": 3}), ("2-methylbutane", {"a": 1, "b": 2, "c": 3}), ("but-1-ene", {"a": 2, "b": 3, "c": 4}), ("ethylbenzene", {"a": 1, "b": 2, "c": 5})]


@figure("o1-12-check-weakest-bond", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four skeletal formulas with letters at some of their carbon atoms. A: pentane. B: 2-methylbutane. C: but-1-ene. D: ethylbenzene.")
def check_weakest_bond(c):
    page(c, FULL, H)
    for k, (name, places) in enumerate(FOUR):
        x = 0.5 + (0, 3.5, 6.6, 9.8)[k]
        d = put(c, lambda cc, p: skeletal(cc, name, p, bond=0.74), x, 2.5)
        words(c, x + 0.1, 0.45, "ABCD"[k], "accent")
        for letter, n in places.items():
            here = d.atom(n)
            used = sorted(math.degrees(math.atan2(*(d.at[j] - here)[::-1])) % 360 for j in d.mol._near(n - 1))
            wide, start = max(((b - a) % 360 or 360, a) for a, b in zip(used, used[1:] + used[:1]))
            t = math.radians(start + wide / 2)                      # the middle of the widest free angle
            p = here + 0.34 * np.array([math.cos(t), math.sin(t)])
            words(c, p[0], p[1], letter)
