"""B1, Chapter 4, fig:pep-side-places. A look down a helix and along the edge of a strand."""

import math

from _b1 import STRUT, page, tint
from _b1_04 import HELIX, STRAND
from chb.figlib import FULL, figure


@figure("b1-04-where-side-chains-go", size=(FULL, 2.7), kind="drawing",
        alt="Left, the view down a helix from its amino end: eight residues with numbers on a circle, each 100 degrees further round, clockwise. A side chain points "
            "outwards from each one. Residue 8 stands almost at the place of residue 1. Right, a strand from its edge: a zigzag line of seven "
            "residues with side chains that point up and down in turn.")
def draw(c):
    page(c, FULL, 2.7)
    x, y, r = 3.1, 3.55, 1.45
    at = [(math.radians(90 - 100 * k)) for k in range(8)]
    p = [(x + r * math.cos(a), y + r * math.sin(a)) for a in at]
    for k in range(6, -1, -1):
        c.segment(p[k], p[k + 1], color=tint(HELIX, 0.1 * k), width=3.2 - 0.28 * k)
    for k in range(7, -1, -1):
        a, far = at[k], r + (1.35 if k == 7 else 1.0)
        q = (x + far * math.cos(a), y + far * math.sin(a))
        c.segment(p[k], q, color="ink", width=1.2)
        c.circle(q, 0.2, n=36, fill="#E5E7EB", color="muted", width=0.9)
        c.circle(p[k], 0.27, n=48, fill=tint(HELIX, 0.82), color=HELIX, width=1.0)
        c.text(p[k], str(k + 1))
    c.path([(x + 0.55 * math.cos(math.radians(90 - 5 * k)), y + 0.55 * math.sin(math.radians(90 - 5 * k))) for k in range(21)], color="ink", width=1.0, arrow="->")
    c.text((x - 0.12, y - 0.05), r"100°", color="ink")
    c.text((x, 0.25), STRUT + "down the helix", color="mutedtext")
    z = [(7.1 + 0.93 * k, 3.4 + (0.33 if k % 2 == 0 else -0.33)) for k in range(7)]
    c.path(z, color=STRAND, width=3.0)
    for k, (u, v) in enumerate(z):
        s = 1 if k % 2 == 0 else -1
        c.segment((u, v), (u, v + 1.15 * s), color="ink", width=1.2)
        c.circle((u, v + 1.15 * s), 0.2, n=36, fill="#E5E7EB", color="muted", width=0.9)
        c.circle((u, v), 0.27, n=48, fill=tint(STRAND, 0.82), color=STRAND, width=1.0)
        c.text((u, v), str(k + 1))
    c.text((9.9, 0.25), STRUT + "a strand from its edge", color="mutedtext")
