"""O1, Chapter 13, fig:oxy-turn. Water, methanol and methoxymethane with the calculated charge on their skin, the still picture of
interactive/alcohol-turn. The charges are those of MMFF94 (rdkit 2026.09.3); the force field counts the hydrogens on carbon as 0."""

import numpy as np
from _o1_13 import page, record, words
from _o1_charge import chargemap, strip

from chb import molecule as mo
from chb.figlib import FULL, figure

COLOURS = "real"
H = 2.35
THREE = (("water", "water", (1, 2, 3), {1: -0.86, 2: 0.43, 3: 0.43}),
         ("methanol", "methanol", (2, 1, 6), {1: 0.28, 2: -0.68, 6: 0.40}),
         ("dimethyl-ether", "methoxymethane", (2, 1, 3), {1: 0.28, 2: -0.56, 3: 0.28}))


def upright(places, o, a, b):
    """The molecule turned so that the atoms a, o and b lie in the page, with o on top and its lone pairs up."""
    p = np.asarray(places, float)
    u, v = (p[k - 1] - p[o - 1] for k in (a, b))
    u, v = u / np.linalg.norm(u), v / np.linalg.norm(v)
    down, side = (u + v) / np.linalg.norm(u + v), (v - u) / np.linalg.norm(v - u)
    m = np.array([side, -down, np.cross(side, -down)])
    assert abs(np.linalg.det(m) - 1) < 1e-9
    return (p - p[o - 1]) @ m.T


@figure("o1-13-alcohol-turn", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Three molecules with coloured skins side by side. Water: red at the top beside the oxygen atom, and two blue places at the bottom on the two hydrogen atoms. Methanol: red at the "
            "top and one blue place on the hydrogen atom of OH. Methoxymethane: red at the top and no strong blue place.")
def alcohol_turn(c):
    page(c, FULL, H)
    for k, (name, said, (o, a, b), charges) in enumerate(THREE):
        x = 2.2 + 4.5 * k
        mol = record(name)
        chargemap(c, mol, charges, at=(x, 3.75), turn=0, tilt=0, scale=0.62, xyz=upright(mo.solid(mol)[1], o, a, b))
        words(c, x, 1.55, said)
    strip(c, 4.2, 0.35, 5.0)
