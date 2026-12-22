"""P1, Chapter 10, fig:lew-problem-unknown-ion. A particle of chlorine and two oxygen atoms; its charge is asked."""

import numpy as np
from _p1_10 import MARK, Dots, draw

from chb.figlib import WIDE, figure

T = np.radians(55)
ION = Dots([("O", -np.sin(T), -np.cos(T)), ("Cl", 0, 0), ("O", np.sin(T), -np.cos(T))], {(0, 1): 1, (1, 2): 1}, [6, 4, 6])
assert ION.electrons == 20 and ION.full and ION.charges == [-1, 1, -1]


@figure("p1-10-problem-unknown-ion", size=(WIDE * 0.72, 1.35), kind="structure",
        alt="A dot drawing in square brackets. Cl in the middle has two lone pairs and a single line to each of two O atoms, and each O "
            "has three lone pairs. Outside the bracket, where the charge should stand, there is a question mark.")
def unknown(c):
    c.fixed = 1.0
    a = 35
    draw(c, ION, (-1.1 * np.sin(T), -1.1 * np.cos(T)), bond=1.1, signs=False,
         angles={1: [45, 135], 0: [180 - 35, 180 + a, -55], 2: [35, -35, 235]})
    for s in (-1, 1):
        c.path([(s * 1.75, 0.55), (s * 1.95, 0.55), (s * 1.95, -1.15), (s * 1.75, -1.15)], width=1.1)
    c.text((2.25, 0.5), "?", pos="center", color=MARK)
