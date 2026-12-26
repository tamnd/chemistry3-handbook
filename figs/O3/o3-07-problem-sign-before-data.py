"""O3, Chapter 7, fig:ham-problem-sign. Four reactions with the changing place in colour; the slopes are in the solution."""

import math

import numpy as np
from _o3_07 import FULL, OUT, PARA, figure, general, letter, page, ring, say

R3 = math.sqrt(3) / 2


def two_rings():
    """A CHCl group between two rings, with a guest G in the left one: SMILES and the places of the atoms."""
    xy = {7: (0, 0), 8: (0, 1)}
    for first, side in ((1, -1), (11, 1)):
        m = np.array([side * 2 * R3, -1.0])
        start = 30 if side < 0 else 150
        for k in range(6):
            a = math.radians(start - side * 60 * k * -1)
            xy[first + k] = tuple(m + (math.cos(a), math.sin(a)))
    xy[24] = tuple(np.array([-4 * R3 + R3 * 0, -2.0]) + (R3 * 0.0, 0))
    return ("[c:4]1([CH3:24])[cH:5][cH:6][c:1]([CH:7]([Cl:8])[c:11]2[cH:12][cH:13][cH:14][cH:15][cH:16]2)[cH:2][cH:3]1", xy)


@figure("o3-07-problem-sign-before-data", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Four molecules with a guest G. A: an aniline and an acyl chloride, the nitrogen atom coloured. B: the ion of an aniline, which "
            "gives a proton to water, the NH3 plus group coloured. C: a phenol, which gives a proton to water, the OH group coloured. D: a "
            "chloride between two rings, which loses its chlorine, the chlorine coloured.")
def problem_sign(c):
    page(c, FULL, 2.3)
    rows = (("amine", 1.55, r"$\mathrm{R{-}CO{-}Cl}$", ("gives a pair to", "an acyl chloride")), ("ammonium", 4.3, "", ("gives a proton", "to water")),
            ("phenol", 7.1, "", ("gives a proton", "to water")))
    for k, (side, x, partner, words) in enumerate(rows):
        ring(c, side, x, 3.55, up=True, bond=0.62, anchor=1, para="G", colours={24: PARA, 7: OUT})
        say(c, x, 0.8, words[0], "mutedtext")
        say(c, x, 0.36, words[1], "mutedtext")
    smiles, xy = two_rings()
    general(c, smiles, 10.9, 3.75, xy, names={24: "G"}, colours={24: PARA, 8: OUT}, bond=0.62, anchor=7)
    say(c, 10.9, 0.8, "loses its chlorine", "mutedtext")
    say(c, 10.9, 0.36, "with the pair", "mutedtext")
    for x, t in ((0.5, "A"), (3.3, "B"), (6.1, "C"), (9.0, "D")):
        letter(c, x, 5.2, t)
