"""O1, Chapter 6, fig:mir-test-fails. meso-2,3-Dibromobutane, and penta-2,3-diene with its mirror image."""

import numpy as np
from _o1_06 import WRONG, grey, laid, page, plane, rows, words

from chb.figlib import FULL, figure, models, molecules

COLOURS = "real"


def folded(mol):
    """meso-2,3-Dibromobutane turned about its middle bond until one half is the mirror image of the other in the plane x = 0."""
    full, at = rows(mol)
    a, b = at[1], at[3]
    x = (b - a) / np.linalg.norm(b - a)
    at = at - (a + b) / 2
    y = at[2] - at[1] - ((at[2] - at[1]) @ x) * x       # the bromine atoms stand above
    y /= np.linalg.norm(y)
    at = at @ np.array([x, y, np.cross(x, y)]).T
    of = [next(i for i in range(6) if full._bond(i, h) is not None) for h in range(6, len(at))]
    pairs = {0: 5, 1: 3, 2: 4}
    for i, j in ((0, 5), (1, 3)):
        left, right = ([6 + k for k, p in enumerate(of) if p == q] for q in (i, j))
        pairs.update(zip(left, right))
    for i, j in pairs.items():
        at[j] = at[i] * (-1, 1, 1)
    near = min(np.linalg.norm(at[i] - at[j]) for i in range(len(at)) for j in range(i))
    assert near > 1.0 and abs(np.linalg.norm(at[1] - at[3]) - np.linalg.norm(a - b)) < 1e-6, near
    return at


@figure("o1-06-where-the-test-fails", size=(FULL, 3.1), aspect="auto", kind="molecule-3d",
        alt="Above, a model of meso-2,3-dibromobutane with a broken line through its middle bond: each atom at the left has a partner at the right. "
            "Below, a model of penta-2,3-diene and its mirror image on the two sides of a broken line. The two do not match.")
def fails(c):
    page(c, FULL, 3.1)
    m = 2.54 * FULL / 2
    meso = molecules.structure("structures/2-3-dibromobutane-meso.yaml")
    at = folded(meso)
    models.molecule(c, meso, turn=0, tilt=22, scale=0.72, at=(m, 5.95), xyz=at)
    plane(c, m, 4.35, m, 7.7)
    words(c, 1.9, 6.3, "two centres,")
    words(c, 1.9, 5.85, "no hand", WRONG)
    c.segment((0.3, 4.05), (13.1, 4.05), color="light", width=0.8)
    diene = molecules.structure("structures/penta-2-3-diene.yaml")
    _, at = rows(diene)
    ends = [np.cross(at[i] - at[j], at[j] - at[2]) for i, j in ((0, 1), (4, 3))]
    assert abs(ends[0] @ ends[1]) < 0.02 * np.linalg.norm(ends[0]) * np.linalg.norm(ends[1])    # the two ends stand at right angles
    image = at * (-1, 1, 1)
    seven = [0, 1, 2, 3, 4, 8, 9]                       # the five carbon atoms and the hydrogen atoms of C2 and C4
    miss = min(laid(at[seven], image[seven], order)[1] for order in ([0, 1, 2, 3, 4, 5, 6], [4, 3, 2, 1, 0, 6, 5]))
    assert miss > 0.2, miss                             # it does not match, whichever end is laid on which
    gap = 3.15
    models.molecule(c, diene, turn=20, tilt=24, scale=0.72, at=(m - gap, 2.2), xyz=at)
    models.molecule(c, diene, turn=-20, tilt=24, scale=0.72, at=(m + gap, 2.2), xyz=image)
    plane(c, m, 1.0, m, 3.7)
    words(c, m - gap, 0.45, "no centre, a hand")
    words(c, m + gap, 0.45, "its mirror image")
    grey(c, m, 0.45, "mirror")
