"""O1, Chapter 6, fig:mir-plane-molecule. Propan-2-ol with its mirror plane through O, C and H."""

import numpy as np
from _o1_06 import WRONG, grey, page, rows, tint, words

from chb.figlib import WIDE, figure, models, molecules

COLOURS = "real"
TURN, TILT, SCALE = 15, 14, 0.98


def even(mol):
    """The record with x across the mirror plane: the plane goes through C2, O and the hydrogen atom of C2, and each place is the
    mean of itself and of its mirror partner."""
    full, at = rows(mol)
    at = at - at[1]
    n = np.cross(at[2], at[7])
    n /= np.linalg.norm(n)
    n = n if at[3] @ n > 0 else -n
    up = at[2] / np.linalg.norm(at[2])
    at = at @ np.array([n, up, np.cross(n, up)]).T
    flip = at * (-1, 1, 1)
    partner = [int(np.argmin(np.linalg.norm(flip - p, axis=1) + 9 * np.array([a.symbol != full.atoms[i].symbol for a in full.atoms])))
               for i, p in enumerate(at)]
    assert sorted(partner) == list(range(len(at))) or partner[8] == 8, partner
    out = (at + flip[partner]) / 2
    o, h = out[2], out[8]                               # the bond O-H keeps its length in the plane
    out[8] = o + (h - o) / np.linalg.norm(h - o) * 0.97
    moved = np.linalg.norm(out - at, axis=1)
    assert max(np.delete(moved, 8)) < 0.12, moved
    assert np.allclose(out[[1, 2, 7, 8], 0], 0)
    return out * (-1, 1, -1)                            # half a turn: the hydrogen atom of C2 comes to the front


@figure("o1-06-plane-through-a-molecule", size=(WIDE, 2.35), aspect="auto", kind="molecule-3d",
        alt="A model of propan-2-ol with a pale plane that goes through its middle carbon atom, the hydrogen atom of this carbon atom, "
            "and the O and H of the OH group. One CH3 group is on the left of the plane, the other on the right, and each is the mirror image of the other.")
def through(c):
    page(c, WIDE, 2.35)
    mol = molecules.structure("structures/propan-2-ol.yaml")
    at = even(mol)
    o = np.array([5.4, 2.75])
    corners = [(0, -1.35, -2.1), (0, -1.35, 2.1), (0, 2.3, 2.1), (0, 2.3, -2.1)]
    flat = [tuple(models._place(np.array(p, float), TURN, TILT, o, SCALE)[0]) for p in corners]
    depth = -0.35                                       # behind the atoms that lie in it, before the group on the far side
    sheet = (depth, lambda: c.path(flat, closed=True, fill=tint(WRONG, 0.88), color=WRONG, width=1.0, dash="dashed"))
    models.molecule(c, mol, turn=TURN, tilt=TILT, scale=SCALE, at=tuple(o), xyz=at, more=[sheet])
    words(c, 1.75, 0.35, "one $\\mathrm{CH_3}$")
    words(c, 9.05, 0.35, "the other $\\mathrm{CH_3}$")
    grey(c, 8.3, 5.45, "the mirror plane")
