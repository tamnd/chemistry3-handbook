"""E1, Chapter 9, fig:scl-held. One iron ion in the arms of three oxalate ions, drawn flat."""

import math
from dataclasses import replace

from _e1 import page
from _e1_09 import FE3, METAL, ion

from chb.figlib import WIDE, figure
from chb.figlib import molecules as mo

OXALATE = mo.structure("structures/oxalate.yaml")
BOND, FAR = 0.78, 1.62                      # the length of a bond on the page, and the way from the iron to the middle of the two oxygens


def turned(mol, angle):
    """The record with its two single oxygens at the side of the iron, which is at (0, 0), and then turned."""
    ca, sa = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    mx = (mol.xy[0][0] + mol.xy[5][0]) / 2
    pts = [(x - mx, y - mol.xy[0][1] + FAR / BOND) for x, y in mol.xy]
    return replace(mol, xy=tuple((x * ca - y * sa, x * sa + y * ca) for x, y in pts))


@figure("e1-09-iron-is-held", size=(WIDE, 2.7), kind="structure",
        alt="One iron ion with three plus in the middle and three oxalate ions round it. Each oxalate turns two oxygen atoms with a minus to the "
            "iron. Six dashed lines go from the iron to these six oxygen atoms.")
def held(c):
    page(c, WIDE, 2.7)
    m = (3.6, 2.95)
    for angle in (0, 120, 240):
        mol = turned(OXALATE, angle)
        d = mo.skeletal(c, mol, at=(m[0] + BOND * mol.xy[0][0], m[1] + BOND * mol.xy[0][1]), bond=BOND)
        for i in (0, 5):
            p = d.at[i]
            r = math.hypot(p[0] - m[0], p[1] - m[1])
            u = ((p[0] - m[0]) / r, (p[1] - m[1]) / r)
            c.segment((m[0] + 0.4 * u[0], m[1] + 0.4 * u[1]), (p[0] - 0.27 * u[0], p[1] - 0.27 * u[1]), color=METAL, width=1.1, dash="dashed")
    ion(c, m, FE3, 0.36, METAL)
    for k, words in enumerate(("6 oxygen atoms hold", "one iron ion.", "It stays in the water", "and leaves with it.")):
        c.text((7.3, 3.7 - 0.5 * k), words, pos="right", gap=0)
