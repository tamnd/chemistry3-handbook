"""O2, Chapter 1, fig:mov-fold. Methanal before and after the hydroxide ion has added, in space."""

import math

import numpy as np
from _o2 import IN, page
from _o2_01 import say

from chb import molecule as mo
from chb.figlib import FULL, figure, models, molecules

H = 2.25
S3 = math.sqrt(3) / 2
FLAT = [(0, 0, 0), (1.205, 0, 0), (-0.588, 0, -0.943), (-0.588, 0, 0.943)]
F = math.radians(19.47)                       # the fold of the three old bonds, from 120 to 109.5 degrees


def down(deg, r):
    a = math.radians(deg)
    return (r * math.cos(F) * math.cos(a), -r * math.sin(F), r * math.cos(F) * math.sin(a))


# O of the new bond, C, the old O, the H on the new O, and the two old H
AFTER = [(0, 1.42, 0), (0, 0, 0), down(0, 1.32), (-0.9, 1.75, 0), down(120, 1.10), down(240, 1.10)]


@figure("o2-01-flat-becomes-tetrahedral", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Left: a flat molecule of methanal with balls for C, O and two H atoms, and a hydroxide ion with its minus sign above the carbon atom. An arrow leads to the right. Right: the carbon atom has a new bond up to the "
            "oxygen atom of hydroxide, its three old bonds point down and outward, and the old oxygen atom has the minus sign. The angle between two old bonds is about 120 degrees before and about 109.5 degrees after.")
def fold(c):
    page(c, FULL, H)
    flat = molecules.structure("structures/formaldehyde.yaml")
    turn, tilt, scale = 25, 14, 1.12
    a = (3.0, 1.95)
    ion = mo.molecule({"id": "hydroxide", "name": "hydroxide", "smiles": "[OH-]", "charge": -1, "space": {"source": "by hand", "xyz": [(0, 0, 0), (-0.9, 0.35, 0)]}})
    w = np.array([-0.45, 2.35, 0])
    models.molecule(c, flat, turn, tilt, scale, a, xyz=FLAT, more=models.pieces(c, ion, turn, tilt, scale, a, xyz=[tuple(w), tuple(w + (-0.9, 0.3, 0))]))
    o = np.array(a) + scale * models.view(w, turn, tilt)[:2]
    c.label(o + (0.42, 0.3), "-", pos="center", gap=0)
    c.arrow(np.array(a) + scale * models.view(w * 0.78, turn, tilt)[:2], np.array(a) + scale * models.view(w * 0.27, turn, tilt)[:2], color=IN, width=1.2)
    molecules.reaction_arrow(c, (6.1, 2.6), "<=>", 1.2)
    after = mo.molecule({"id": "adduct", "name": "adduct", "smiles": "OC[O-]", "charge": -1, "space": {"source": "by hand", "xyz": AFTER}})
    b = (10.0, 2.25)
    p, q = (np.array(b) + scale * models.view(np.array(v, float), turn, tilt)[:2] for v in ((0, 0.37, 0), (0, 1.05, 0)))
    models.molecule(c, after, turn, tilt, scale, b, xyz=AFTER)
    c.segment(p, q, color=IN, width=3.2)
    o = np.array(b) + scale * models.view(np.array(AFTER[2], float), turn, tilt)[:2]
    c.label(o + (0.42, 0.3), "-", pos="center", gap=0)
    say(c, 3.1, 0.4, "flat: about 120° between the old bonds")
    say(c, 9.9, 0.4, "folded: about 109.5°")
