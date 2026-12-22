"""F4, Chapter 4, fig:cpx-models. Models of cis- and trans-[PtCl2(NH3)2], seen from a little above the plane.

The angles at platinum are 90 degrees by drawing, the lengths are 2.33 A to chlorine and 2.05 A to nitrogen, and each
ammonia has three hydrogens at 1.01 A, 109.5 degrees from the platinum.
"""

import math

from _f4_models import model
from _f4_tags import MARK, page

from chb.figlib import FULL, figure

PTCL, PTN, NH, OUT = 2.33, 2.05, 1.01, math.radians(180 - 109.5)


def build(places):
    """places has "Cl" or "N" at the angles 0, 90, 180 and 270 degrees in the flat plane, where y is up."""
    atoms, xyz, bonds = ["Pt"], [(0.0, 0.0, 0.0)], []
    for k, what in enumerate(places):
        a = math.radians(90 * k)
        u, side = (math.cos(a), 0.0, math.sin(a)), (-math.sin(a), 0.0, math.cos(a))
        d = PTCL if what == "Cl" else PTN
        here = len(atoms)
        atoms.append(what)
        xyz.append((d * u[0], 0.0, d * u[2]))
        bonds.append((0, here))
        if what == "N":
            for h in range(3):
                b = math.radians(90 + 120 * h)
                r, up = NH * math.sin(OUT), NH * math.cos(OUT)
                p = [xyz[here][i] + up * u[i] + r * (math.cos(b) * side[i] + math.sin(b) * (0, 1, 0)[i]) for i in range(3)]
                atoms.append("H")
                xyz.append(tuple(p))
                bonds.append((here, len(atoms) - 1))
    return atoms, xyz, bonds


@figure("f4-04-square-model", size=(FULL, 1.75), aspect="auto", kind="molecule-3d",
        alt="Two models of balls and sticks, each flat like a coin and seen from a little above. In the middle of each is "
            "platinum. Left, cis: the two chlorines are side by side at the right, and the two nitrogens with their hydrogens "
            "at the left. Right, trans: chlorine is across from chlorine and nitrogen across from nitrogen.")
def square_model(c):
    page(c, FULL, 1.75)
    for x, places, name in ((3.5, ("Cl", "Cl", "N", "N"), "cis"), (9.9, ("Cl", "N", "Cl", "N"), "trans")):
        atoms, xyz, bonds = build(places)
        model(c, atoms, xyz, bonds, turn=45 if name == "cis" else 32, tilt=30, scale=0.72, at=(x, 2.4))
        c.text((x, 0.35), rf"\strut \textit{{{name}}}", color=MARK)
