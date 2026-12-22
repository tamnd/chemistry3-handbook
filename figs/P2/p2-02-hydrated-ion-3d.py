"""P2, Chapter 2, fig:sol-hydrated-ion-3d. Six water molecules around a sodium ion and around a chloride ion, in space.

The still picture of interactive/hydrated-ion. The distances are those of mancinelli2007, Table 4. The six directions
are those of an octahedron, a drawn choice near the mean numbers of Table 5: 5.3 oxygen atoms at Na+, 6.0 hydrogen atoms
at Cl-. The turns of the molecules about their directions are chosen for the picture.
"""

import math

from chb.figlib import FULL, figure
from chb.figlib import elements as el

NA_O, CL_O = 2.34, 3.16
OH, HALF = 0.97, math.radians(52.25)
AXES = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
SIDES = ((0, 1, 0), (0, 0, 1), (0, 0, 1), (1, 0, 0), (1, 0, 0), (0, 1, 0))


def waters(ion):
    """The atoms (symbol, x, y, z) of the six molecules, in angstroms."""
    out = []
    for u, v in zip(AXES, SIDES, strict=True):
        long = NA_O if ion == "Na" else CL_O
        o = [long * p for p in u]
        out.append(("O", *o))
        if ion == "Na":                                # both hydrogen atoms away from the ion
            for s in (-1, 1):
                out.append(("H", *(o[i] + OH * (math.cos(HALF) * u[i] + s * math.sin(HALF) * v[i]) for i in range(3))))
        else:                                          # one hydrogen atom on the line to the ion
            out.append(("H", *(o[i] - OH * u[i] for i in range(3))))
            a = 2 * HALF
            out.append(("H", *(o[i] + OH * (-math.cos(a) * u[i] + math.sin(a) * v[i]) for i in range(3))))
    return out


def project(p, turn, tilt):
    """The place on the page and the depth, after a turn about the upright axis and a tilt of it."""
    x, y, z = p
    a, b = math.radians(turn), math.radians(tilt)
    x, y = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
    return x, z * math.cos(b) + y * math.sin(b), -y * math.cos(b) + z * math.sin(b)


@figure("p2-02-hydrated-ion-3d", size=(FULL, 2.55), panels=2, kind="molecule-3d",
        alt="Two ions in space, each with six water molecules: in front, behind, left, right, above and below. Around "
            "the small sodium ion the oxygen atoms are inside. Around the larger chloride ion one hydrogen atom of each "
            "molecule points inward, and the shell is wider.")
def hydrated_ion(*panels):
    for c, ion, size, words in zip(panels, ("Na", "Cl"), (0.95, 1.5), ("sodium ion", "chloride ion"), strict=True):
        balls = [(ion, 0.0, 0.0, 0.0), *waters(ion)]
        seen = sorted((project(p, 28, 22)[2], s, project(p, 28, 22)) for s, *p in balls)
        for _, s, (x, y, _depth) in seen:
            charge = 0 if s != ion else (1 if ion == "Na" else -1)
            el.atom(c, (x, y), s, r={"O": 0.66, "H": 0.42}.get(s, size), show="none" if s in "OH" else "symbol",
                    charge=charge, size="small")
        c.text((0, -5.0), words)
        c.view(-4.6, 4.6, -5.5, 4.4)
