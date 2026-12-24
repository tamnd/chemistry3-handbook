"""O2, Chapter 10, fig:dir-turn. The ion C6H7+ in space, along the plane of the ring and from above. interactive/arenium-turn turns it."""

import math

import numpy as np
from _o2 import page
from _o2_10 import POOR, say

from chb import molecule as mo
from chb.figlib import FULL, figure, models

H = 2.65
R, CH = 1.40, 1.09                               # a regular ring, chosen for the drawing: the measured bonds are not all equal
OUT, UP = 0.62, 0.90                             # the two H atoms of CH2: outward, and above or below the plane


def ion():
    """The ion as a molecule with places: C1 has two H atoms, and it stands at the right."""
    mol = mo.read("C1C=CC=C[CH+]1")
    ring = [np.array([math.cos(math.radians(60 * k)), 0.0, math.sin(math.radians(60 * k))]) for k in range(6)]
    far = [(R + CH) * u for u in ring[1:]]
    two = [(R + OUT) * ring[0] + np.array([0.0, s * UP, 0.0]) for s in (1, -1)]
    for b in mol.bonds:
        b.order = 1                              # the two double bonds and the plus go round, so the sticks do not name them
    mol.record = {"id": "benzenium", "space": {"xyz": [tuple(p) for p in [R * u for u in ring] + two + far]}}
    return mol, ring


@figure("o2-10-arenium-turn", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="The ion C6H7 with a plus as balls and sticks in two views. Along the plane all six carbon atoms lie on one line, and at the right end one H atom stands above the line and one below. From above you see the ring, and a dashed blue line runs along the five flat carbon atoms and stops at the one with two H atoms.")
def turned(c):
    page(c, FULL, H)
    mol, ring = ion()
    scale = 1.05
    for (x, turn, tilt), words in zip(((3.3, 0, 4), (9.9, -20, 62)), ("along the plane", "from above"), strict=True):
        at = np.array((x, 4.05))
        models.molecule(c, mol, turn, tilt, scale, at)
        if tilt > 40:
            band = [0.62 * R * np.array([math.cos(math.radians(a)), 0.0, math.sin(math.radians(a))]) for a in range(60, 301, 6)]
            c.path([at + scale * models.view(p, turn, tilt)[:2] for p in band], color=POOR, width=1.4, dash="dashed")
            c.text(at, "+", color=POOR)
        say(c, x, 0.75, words)
    say(c, 6.73, 0.28, "blue: the plus belongs to five carbon atoms", POOR)
