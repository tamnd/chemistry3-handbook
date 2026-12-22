"""P1, Chapter 11, fig:sha-tetrahedron-in-a-cube. Methane in a cube, and the triangle that gives its angle."""

import itertools
import math

import numpy as np
from _p1_11 import IDEAL, MARK

from chb.figlib import WIDE, figure, models, molecules

METHANE = molecules.structure("structures/methane.yaml")
A = 0.6276                                                  # half an edge of the cube, in angstroms, from the record
TURN, TILT, SCALE = 24, 14, 1.75
assert round(2 * math.degrees(math.atan(math.sqrt(2))), 2) == round(IDEAL, 2) == 109.47


def ball(c, p, symbol, light):
    """A small ball with its letter, so that the lines of the cube stay in sight."""
    c.circle(p, 0.2, n=48, fill="white" if light else "#43474D", color="ink", width=0.8)
    c.label(p, f"\\mathrm{{{symbol}}}", pos="center", size="footnotesize", color="ink" if light else "white")


@figure("p1-11-tetrahedron-in-a-cube", size=(WIDE, 2.2), panels=2, share=False, kind="molecule-3d",
        alt="Left a cube with a carbon atom in the middle and a hydrogen atom at every second corner. A line joins the two "
            "hydrogen atoms on the top. Right a triangle: from the carbon up to the middle of the top is half an edge, and "
            "from there to a hydrogen atom is half an edge times the root of two. The angle at the carbon is half of "
            "109.5 degrees.")
def tetrahedron_in_a_cube(a, b):
    view = {"turn": TURN, "tilt": TILT, "at": (0, 0), "scale": SCALE}
    corners = list(itertools.product((-A, A), repeat=3))
    parts = []
    for p, q in itertools.combinations(corners, 2):
        if sum(i != j for i, j in zip(p, q, strict=True)) == 1:
            mid = (np.array(p) + np.array(q)) / 2
            u, v = (models._place(np.array(w), **view)[0] for w in (p, q))
            back = models.view(mid, TURN, TILT)[2] < 0
            parts.append((models.view(mid, TURN, TILT)[2], lambda u=u, v=v, back=back: a.segment(
                u, v, color="muted", width=0.7, dash="dashed" if back else "solid")))
    top = [np.array(p) for p in ((A, A, A), (-A, A, -A))]
    u, v, m, o = (models._place(w, **view)[0] for w in (*top, np.array((0, A, 0)), np.zeros(3)))
    parts.append((0.55, lambda: a.segment(u, v, color=MARK, width=1.4)))
    parts.append((0.55, lambda: a.segment(o, m, color=MARK, width=1.4)))
    full, places = models.mo.solid(METHANE)
    for atom, p in zip(full.atoms, np.array(places), strict=True):
        q, z, _ = models._place(p, **view)
        light = atom.symbol == "H"
        if light:
            parts.append((z / 2, lambda q=q: a.segment(o, q, width=1.3)))
        parts.append((z + 5, lambda q=q, light=light, s=atom.symbol: ball(a, q, s, light)))
    a.fixed = 1.0
    for _, draw in sorted(parts, key=lambda t: t[0]):
        draw()
    a.caption = "methane in a cube"

    k = 1.35
    c0, mid, h1, h2 = (0, 0), (0, k), (k * math.sqrt(2), k), (-k * math.sqrt(2), k)
    b.fixed = 1.0
    for h in (h1, h2):
        b.segment(c0, h, width=1.1)
        b.segment(mid, h, color=MARK, width=1.2)
    b.segment(c0, mid, color=MARK, width=1.2)
    b.right_angle(mid, c0, h1)
    for p, symbol in ((h1, "H"), (h2, "H"), (c0, "C")):
        ball(b, p, symbol, symbol == "H")
    b.angle(c0, h1, mid, r"\tfrac{\theta}{2}", r=17)
    b.label((k * math.sqrt(2) / 2, k), r"\sqrt2\,a", pos="above")
    b.label((0, 0.72 * k), "a", pos="left")
    b.caption = "the carbon and the upper two H"
