"""F7, Chapter 6, fig:chr-which-row. For the check: four patterns on water."""

import numpy as np
from _f7 import page
from _f7_06 import MIRROR, TURN, X, Y, Z, dart, models, molecules, spot3
from _f7_groups import CLASS, HEAD, ROWS, act

from chb.figlib import FULL, figure

O, H1, H2 = (0, 0, 0.1173), (0, -0.7572, -0.4692), (0, 0.7572, -0.4692)
ANSWER = ("B2", "A1", "B1", "A2")


def row_of(marks=None, steps=None):
    """The row of a pattern of signs on the two hydrogen atoms, or of small steps, from the moves."""
    found = []
    for r, line in ROWS["C2v"].items():
        good = True
        for (moves, value) in zip(CLASS["C2v"], line, strict=True):
            m = moves[0]
            pairs = [(p, v) for p, v in (marks or steps).items()]
            for p, v in pairs:
                q = act(m, p)
                to = min((marks or steps), key=lambda s: np.linalg.norm(np.subtract(s, q)))
                new = v if marks else act(m, v)
                good &= bool(np.allclose(np.multiply(value, (marks or steps)[to]), new, atol=1e-6))
        found += [r] if good else []
    assert len(found) == 1 and HEAD
    return found[0]


@figure("f7-06-check-which-row", size=(FULL, 1.9), kind="molecule-3d",
        alt="Four molecules of water at a slant, with the letters a to d. a: plus on the left and minus on the right hydrogen atom. b: plus on both. c: a small arrow from the oxygen atom along x, out of the plane of the molecule. d: small arrows from the two hydrogen atoms, one along x and one against x.")
def which(c):
    page(c, FULL, 1.9)
    mol = molecules.structure("structures/water.yaml")
    xyz = np.array([(p[1], p[2], p[0]) for p in (O, H1, H2)])
    cases = ({H1: 1, H2: -1}, {H1: 1, H2: 1}, {O: (1, 0, 0)}, {H1: (1, 0, 0), H2: (-1, 0, 0)})
    for k, (case, want) in enumerate(zip(cases, ANSWER, strict=True)):
        assert (row_of(marks=case) if k < 2 else row_of(steps=case)) == want
        v = (14, 34, 1.15, (1.75 + 3.1 * k, 2.9))
        more = []
        if k > 1:
            for p, d in case.items():
                more += dart(c, v, p, np.add(p, 1.05 * np.array(d)), X, 2.4, lift=5 if d[0] > 0 else -5)
        models.molecule(c, mol, v[0], v[1], scale=v[2], at=v[3], xyz=xyz, more=more)
        if k < 2:
            for p, s in case.items():
                q = spot3(p, v)[0]
                c.label((q[0] + (0.2 if p == H2 else -0.2), q[1] - 0.55), "+" if s > 0 else "-", pos="center", size="large", color=TURN if s > 0 else MIRROR)
        c.text((v[3][0], 0.5), "abcd"[k])
    w = (14, 34, 0.5, (12.6, 3.75))
    for way, color, word in (((1, 0, 0), X, "x"), ((0, 1, 0), Y, "y"), ((0, 0, 1), Z, "z")):
        for _, draw in dart(c, w, (0, 0, 0), np.array(way), color, 1.4):
            draw()
        c.label(spot3(1.5 * np.array(way), w)[0], word, pos="center", size="small", color=color)
