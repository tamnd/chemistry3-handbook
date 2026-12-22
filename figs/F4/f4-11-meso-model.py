"""F4, Chapter 11, fig:han-meso. meso-Tartaric acid turned so that a mirror stands between its halves."""

import numpy as np
from _f4_11 import in_space, molecules, note, page, tint

from chb import molecule as mole
from chb.figlib import WIDE, figure, models

COLOURS = "real"


def folded(mol):
    """The record with the second half set to the mirror image of the first half, in a plane through the middle of the bond
    from atom 4 to atom 6. Only the turn about that bond is another one than in the record."""
    full, xyz = mole.solid(mol)
    at = np.array(xyz, float)
    a, b = at[3], at[5]
    u = (b - a) / np.linalg.norm(b - a)
    at = at - (a + b) / 2
    seen, more = {3}, [3]                               # the half of atom 4: all that hangs on it without the bond to atom 6
    while more:
        i = more.pop()
        for j in full._near(i):
            if j not in seen and {i, j} != {3, 5}:
                seen.add(j)
                more.append(j)
    pair = {3: 5}
    more = [(3, 5)]
    while more:                                         # walk both halves at the same time
        i, k = more.pop()
        left = [j for j in full._near(i) if j in seen and j not in pair]
        right = [j for j in full._near(k) if j not in seen and j not in pair.values()]
        for j in left:
            m = next(r for r in right if (full.atoms[r].symbol, len(full._near(r)), full._bond(k, r).order)
                     == (full.atoms[j].symbol, len(full._near(j)), full._bond(i, j).order))
            right.remove(m)
            pair[j] = m
            more.append((j, m))
    for j, m in pair.items():
        at[m] = at[j] - 2 * (at[j] @ u) * u
    x = u
    y = at[1] - at[3] - ((at[1] - at[3]) @ x) * x       # the carbon of COOH stands above
    y /= np.linalg.norm(y)
    return full, at @ np.array([x, y, np.cross(x, y)]).T


@figure("f4-11-meso-model", size=(WIDE, 2.2), aspect="auto", kind="molecule-3d",
        alt="A model of meso-tartaric acid. An upright dashed line runs through the middle of the bond between carbon 2 and carbon 3. Each atom at the "
            "left has the same atom at the right, at the same distance from the line. The left centre is R and the right one is S.")
def meso_model(c):
    page(c, WIDE, 2.2)
    mol = molecules.structure("structures/tartaric-acid-meso.yaml")
    full, at = folded(mol)
    two = in_space(mol, 4, at) + in_space(mol, 6, at)
    assert sorted(two) == ["R", "S"]
    near = min(np.linalg.norm(at[i] - at[j]) for i in range(len(at)) for j in range(i))
    assert near > 0.9, near                             # no two atoms sit on each other
    m = 2.54 * WIDE / 2
    if two == "SR":
        at = at * (-1, 1, -1)                           # half a turn about the upright line
        two = in_space(mol, 4, at) + in_space(mol, 6, at)
    c.path([(m - 0.05, 0.75), (m + 0.05, 0.75), (m + 0.05, 5.4), (m - 0.05, 5.4)], closed=True, fill=tint("accent", 0.7), color="muted", width=0.6)
    models.molecule(c, mol, scale=0.72, at=(m, 2.75), xyz=at, turn=0, tilt=45)
    left, right = ("R", "S") if at[3][0] < 0 else ("S", "R")
    if two != "RS":
        left, right = right, left
    note(c, (m - 1.6, 0.4), rf"(\emph{{{left}}}) half", "ink")
    note(c, (m + 1.6, 0.4), rf"(\emph{{{right}}}) half", "ink")
    note(c, (m, 0.4), "mirror")
