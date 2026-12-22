"""P2, Chapter 8, fig:pro-spread-charge. One minus on one oxygen atom, and the same minus on two."""

import dataclasses
import math

from _p2_08 import PROTON

from chb.figlib import FULL, figure, molecules, tint


def mirror(mol):
    """The same ion with its two O atoms in each other's places: a reflection in the line of the two C atoms."""
    s, k = math.sin(math.radians(60)), math.cos(math.radians(60))
    return dataclasses.replace(mol, xy=[(k * x + s * y, s * x - k * y) for x, y in mol.xy])


@figure("p2-08-spread-charge", size=(FULL, 2.3), kind="structure",
        alt="Left, the Lewis structure of the ethoxide ion. Its one oxygen atom has three lone pairs, a minus sign and a "
            "full cloud around it. Right, two Lewis structures of the ethanoate ion with an arrow with two heads between "
            "them. The minus is on the lower oxygen atom in one and on the upper one in the other, and in both a pale "
            "cloud lies around each of the two oxygen atoms.")
def spread_charge(c):
    c.fixed = 1.0
    one = molecules.structure("structures/ethoxide.yaml")
    two = molecules.structure("structures/ethanoate.yaml")
    assert one.charge == two.charge == -1
    y = 0.0
    for mol, x, share in ((one, 0.0, (3,)), (two, 4.6, (3, 4)), (mirror(two), 9.4, (3, 4))):
        b = molecules.lewis(molecules.Canvas(), mol, at=(0.0, 0.0)).box
        at = (x - b[0], y - (b[1] + b[3]) / 2)
        d = molecules.lewis(molecules.Canvas(), mol, at=at)
        for n in share:                                # the same ink in all: one full cloud, or two of half its strength
            c.circle(tuple(d.atom(n)), 0.62, n=48, color=None, fill=tint(PROTON, 0.55 if len(share) == 1 else 0.775))
        molecules.lewis(c, mol, at=at)
    molecules.reaction_arrow(c, (8.35, y), "<->", 0.7)
    c.text((1.5, -2.0), "ethoxide", pos="center")
    c.text((8.7, -2.0), "ethanoate", pos="center")
