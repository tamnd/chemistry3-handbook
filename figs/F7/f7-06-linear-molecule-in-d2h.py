"""F7, Chapter 6, fig:chr-linear. The two bends of carbon dioxide in a brick, and their names."""

import numpy as np
from _f7 import _spot, page
from _f7_06 import X, Y, Z, models, molecules, row
from _f7_groups import CLASS, HEAD, ROWS, act

from chb.figlib import FULL, figure

HALF = (2.0, 0.85, 1.0)


def row_of(way):
    """The row of an arrow at the middle in the direction way, in the axes x, y, z of the brick."""
    values = tuple(round(float(np.dot(way, act(m[0], way)))) for m in CLASS["D2h"])
    assert HEAD
    return next(r for r, v in ROWS["D2h"].items() if v == values)


@figure("f7-06-linear-molecule-in-d2h", size=(FULL, 2.7), kind="molecule-3d",
        alt="Two bricks drawn with broken lines, each with a molecule of carbon dioxide along its length. In the first the carbon atom has an arrow up and the oxygen atoms have arrows down. The name is B2u. In the second the carbon atom has an arrow to the reader and the oxygen atoms have arrows away from the reader. The name is B3u.")
def bends(c):
    page(c, FULL, 2.7)
    mol = molecules.structure("structures/carbon-dioxide.yaml")
    for k, (raw, way, name) in enumerate((((0, 1, 0), (0, 1, 0), "B2u"), ((0, 0, 1), (1, 0, 0), "B3u"))):
        assert row_of(way) == name
        v = (38, 27, 1.15, (3.2 + 6.4 * k, 4.0))
        corner = {s: _spot([a * b for a, b in zip(s, HALF, strict=True)], *v) for s in np.ndindex(2, 2, 2)}
        corner = {tuple(2 * q - 1 for q in s): _spot([(2 * q - 1) * b for q, b in zip(s, HALF, strict=True)], *v) for s in corner}
        more = []
        for s, (p, d) in corner.items():
            for j in range(3):
                if s[j] < 0:
                    t = tuple(1 if i == j else q for i, q in enumerate(s))
                    q, e = corner[t]
                    more.append(((d + e) / 2, lambda p=p, q=q: c.segment(p, q, color="muted", width=0.8, dash="dashed")))
        for at, sign, length in (((0, 0, 0), 1, 1.15), ((1.1621, 0, 0), -1, 1.2), ((-1.1621, 0, 0), -1, 1.2)):
            tip = np.add(at, sign * length * np.array(raw))
            (p, d), (q, e) = _spot(at, *v), _spot(tip, *v)
            more.append(((d + e) / 2 + (6 if e > d else -0.01), lambda p=p, q=q, k=k: c.arrow(p, q, color=(Y, X)[k], width=2.4)))
        models.molecule(c, mol, v[0], v[1], scale=v[2], at=v[3], more=more)
        c.text((3.2 + 6.4 * k, 1.05), ("bends along $y$", "bends along $x$")[k])
        c.label((3.2 + 6.4 * k, 0.45), r"\text{printed as}\ " + row(name), pos="center", color=(Y, X)[k])
    w = (38, 27, 0.68, (6.35, 5.6))
    for raw, color, word in (((0, 0, 1), X, "x"), ((0, 1, 0), Y, "y"), ((1, 0, 0), Z, "z")):
        c.arrow(w[3], _spot(raw, *w)[0], color=color, width=1.5)
        c.label(_spot([1.42 * q for q in raw], *w)[0], word, pos="center", size="small", color=color)
