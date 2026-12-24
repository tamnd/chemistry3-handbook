"""F7, Chapter 5, fig:mtx-stay-ammonia. Which atoms stay under a move of each class, with the two sums."""

import numpy as np
from _f7 import MIRROR, RIGHT, TURN, around, page
from _f7_05 import ATOM, THREE, ammonia, colour, polar

from chb.figlib import FULL, figure

CASES = (("E", "E", (0, 1, 2, 3)), ("C3", "C_3", (0,)), ("s1", r"\sigma", (0, 1)))


@figure("f7-05-stay-or-go-in-ammonia", size=(FULL, 2.7), kind="drawing",
        alt="Ammonia from above three times, with a green ring round each atom that stays. For E all four atoms have a ring: the sums are 4 for the atoms and 12 for the arrows. For the turn C 3 only the nitrogen atom has a ring: 1 and 0. For a mirror the nitrogen atom and one hydrogen atom have rings: 2 and 2.")
def stay(c):
    page(c, FULL, 2.7)
    c.text((1.6, 1.35), "atoms", size="small")
    c.text((1.6, 0.6), "arrows", size="small")
    for k, (name, word, ring) in enumerate(CASES):
        at = (4.2 + 3.6 * k, 3.95)
        if name == "C3":
            around(c, at, 1.55, 8, 104, TURN)
        if name == "s1":
            c.segment(polar(1.5, 180, at), polar(1.65, 0, at), color=MIRROR, width=1.4, dash="dashed")
        ammonia(c, at, 1.05, 0, 0.23, ring=ring)
        c.label((at[0], 6.2), word, pos="center", color=colour(name))
        four = 1 + np.trace(ATOM[name])
        twelve = four * np.trace(THREE[name])
        assert round(four) == len(ring)
        c.label((at[0], 1.35), f"{round(four)}", pos="center", color=RIGHT)
        c.label((at[0], 0.6), f"{round(len(ring) * np.trace(THREE[name])) + 0:d}", pos="center")
        assert round(twelve) == {"E": 12, "C3": 0, "s1": 2}[name]
    c.segment((0.8, 1.75), (12.9, 1.75), color="light", width=0.9)
    c.segment((0.8, 0.98), (12.9, 0.98), color="light", width=0.9)
