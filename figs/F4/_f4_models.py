"""Models of complexes as balls and sticks, from a list of atoms with places and not from a record of structures/.

The view is that of chb.figlib.models: x goes right, y goes up, z comes to the reader. `turn` is about the upright axis,
then `tilt` brings the top to the reader. Lengths are in angstroms. The radius of a ball shows the kind of the atom only.
"""

import math

from chb.figlib import elements
from chb.figlib.models import view

EYE = 16.0
METALS = {"Pt", "Co", "Fe", "Ca"}


def radius(symbol):
    return 0.27 if symbol == "H" else 0.52 if symbol in METALS else 0.42


def _flat(p, scale, at):
    f = EYE / (EYE - p[2])
    return at[0] + scale * f * p[0], at[1] + scale * f * p[1], p[2], f


def place(p, turn=0.0, tilt=0.0, scale=0.55, at=(0.0, 0.0)):
    """Where a point of the model comes on the page."""
    return _flat(view(p, turn, tilt), scale, at)[:2]


def model(c, atoms, xyz, bonds, turn=0.0, tilt=0.0, scale=0.55, at=(0.0, 0.0), least=0.17, bold=(),
          words=None, balls=1.0):
    """atoms are symbols, bonds are pairs of numbers from 0. A ball has its letter when its radius is at least `least`
    in centimetres and no nearer ball covers its middle. bold are the bonds with a wide stick.
    words gives a ball other letters, in TeX, by its number. balls makes all balls
    larger or smaller."""
    seen = view(xyz, turn, tilt)

    def flat(p):
        return _flat(p, scale, at)

    def skin(i, j):
        """The point of ball i where the stick to ball j comes out."""
        p, q = seen[i], seen[j]
        d = 0.93 * balls * radius(atoms[i]) / math.dist(p, q)
        return flat([a + d * (b - a) for a, b in zip(p, q, strict=True)])

    spot = [flat(p) for p in seen]
    size = [balls * scale * s[3] * radius(a) for a, s in zip(atoms, spot, strict=True)]
    parts = []
    for i, j in bonds:
        (x, y, z, _), (u, v, w, _) = skin(i, j), skin(j, i)
        wide = (i, j) in bold or (j, i) in bold
        parts.append(((z + w) / 2, lambda x=x, y=y, u=u, v=v, wide=wide: c.segment(
            (x, y), (u, v), color="muted" if wide else "ink", width=2.6 if wide else 1.3)))
    for i, a in enumerate(atoms):
        x, y, z, _ = spot[i]
        hidden = any(spot[j][2] > z and math.hypot(spot[j][0] - x, spot[j][1] - y) < size[j] + 0.35 * size[i]
                     for j in range(len(atoms)) if j != i)
        show = "symbol" if size[i] >= least and not hidden and i not in (words or {}) else "none"
        parts.append((z + 0.01, lambda x=x, y=y, r=size[i], a=a, show=show: elements.atom(c, (x, y), a, r, show)))
        if i in (words or {}):
            parts.append((z + 0.011, lambda x=x, y=y, w=words[i]: c.label((x, y), w, pos="center", size="scriptsize", tick=True)))
    for _, draw in sorted(parts, key=lambda part: part[0]):
        draw()
    return [(s[0], s[1]) for s in spot]


__all__ = ["METALS", "model", "place", "radius"]
