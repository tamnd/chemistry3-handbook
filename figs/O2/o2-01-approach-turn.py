"""O2, Chapter 1, fig:mov-approach-turn. A partner above the carbon atom of methanal, from two sides. interactive/approach-turn turns it."""

import math

import numpy as np
from _o2 import CENTRE, IN, page
from _o2_01 import petal, say

from chb.figlib import FULL, figure, models, molecules

H = 2.3
FLAT = [(0, 0, 0), (1.205, 0, 0), (-0.588, 0, -0.943), (-0.588, 0, 0.943)]
A = math.radians(105)
FAR = 2.3                                     # chosen for the drawing


@figure("o2-01-approach-turn", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Methanal with the two lobes of the empty cloud at carbon and a partner above it, in two views. From the edge you read the angle of 105 degrees between the C=O bond and the line to the partner. "
            "From behind the carbon atom you see that the partner stands in the middle between the two H atoms.")
def approach(c):
    page(c, FULL, H)
    mol = molecules.structure("structures/formaldehyde.yaml")
    scale = 1.2
    for (x, turn, tilt), words in zip(((3.4, 0, 8), (9.9, 68, 12)), ("from the edge", "from behind the carbon atom"), strict=True):
        at = np.array((x, 2.25))
        see = lambda v: at + scale * models.view(np.array(v, float), turn, tilt)[:2]
        for s in (-1, 1):
            petal(c, see((0, 0.2 * s, 0)), see((-0.25, 1.25 * s, 0)), 0.42, CENTRE, dash="dashed", filled=s == 1)
        models.molecule(c, mol, turn, tilt, scale, at, xyz=FLAT)
        N = np.array([FAR * math.cos(A), FAR * math.sin(A), 0])
        c.segment(see(0.2 * N), see(0.84 * N), color=IN, width=1.0, dash="dotted")
        c.circle(see(N), 0.36, color=IN, width=1.2, fill="white")
        c.label(see(N), "\\mathrm{Nu}", pos="center", color=IN)
        u = see((0, 0, 0)) - see(N)
        u, n = u / np.linalg.norm(u), np.array([-u[1], u[0]]) / np.linalg.norm(u)
        for s in (0.09, -0.09):
            c.circle(see(N) + 0.5 * u + s * n, 0.045, color=None, fill=IN)
        if turn == 0:
            c.path([see((1.02 * math.cos(v), 1.02 * math.sin(v), 0)) for v in np.linspace(0.05, A, 40)], color="ink", width=0.8)
            say(c, *(see((0.85, 0.95, 0))), "105°", pos="right")
        say(c, x, 0.3, words)
