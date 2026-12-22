"""F4, Chapter 5, fig:ske-benzene. The two drawings of benzene, and the six equal sides that a measurement gives."""

import math

from _f4_skel import COUNT, MARK, bonds, hexagon, page, skeleton

from chb.figlib import FULL, figure, molecules

BENZENE = molecules.structure("structures/benzene.yaml")
PLACES = BENZENE.record["space"]["xyz"][:6]
SIDES = [math.dist(PLACES[k], PLACES[k - 1]) for k in range(6)]
assert max(SIDES) - min(SIDES) < 0.0005 and round(100 * SIDES[0], 1) == 139.7


@figure("f4-05-benzene-two-drawings", size=(FULL, 1.8), aspect="auto", kind="structure",
        alt="Two hexagons, each with three double lines. In the second one the double lines are where the first has single ones. "
            "Beside them a hexagon with six equal sides, each 139.7 picometres long, for the molecule that both drawings mean.")
def benzene_two_drawings(c):
    page(c, FULL, 1.8)
    skeleton(c, BENZENE, (1.8, 2.75), bond=1.15)
    bonds(c, hexagon((5.3, 2.75), 1.15), [(k, (k + 1) % 6, *((2, 1) if k % 2 else ())) for k in range(6)])
    c.text((3.55, 2.75), r"\strut or", color="mutedtext")
    c.text((3.55, 0.55), r"\strut two drawings")
    c.segment((7.2, 0.4), (7.2, 4.2), color="light", width=0.8)
    p = hexagon((10.2, 2.75), 1.15)
    c.path(p, closed=True, color=MARK, width=2.2)
    for k in range(6):
        a, b = p[k], p[(k + 1) % 6]
        m = ((a[0] + b[0]) / 2 - 10.2, (a[1] + b[1]) / 2 - 2.75)
        r = 1.33 if abs(m[0]) < 0.9 else 1.42
        if k in (1, 4):
            c.text((10.2 + m[0] * r * 1.18, 2.75 + m[1] * r), "139.7", color=COUNT)
    c.text((10.2, 2.75), r"\strut pm", color=COUNT)
    c.text((10.2, 0.55), r"\strut one molecule, six equal sides")
