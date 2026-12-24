"""F7, Chapter 3, fig:fbd-tries. Bromochlorofluoromethane, its mirror picture, and the picture laid over the molecule."""

import numpy as np
from _f7 import MIRROR, _spot
from _f7_02 import mirror, read, upright
from _f7_03 import RED, page, shown, symbols

from chb.figlib import FULL, elements, figure


def ready():
    """The molecule with its H upright and the C at the zero, and the place of each kind of atom."""
    mol, xyz = read("bromochlorofluoromethane")
    names = symbols((mol, xyz))
    xyz = xyz - xyz[names.index("C")]
    return mol, upright(xyz, xyz[names.index("H")]), names


@figure("f7-03-mirror-picture-tries-to-fit", size=(FULL, 2.3), kind="molecule-3d",
        alt="Left, a molecule with a carbon atom in the middle and hydrogen, bromine, chlorine and fluorine around it. A broken line is the mirror. Next to it the mirror picture, with chlorine and fluorine on exchanged sides. Right, the picture is turned until carbon, hydrogen and bromine lie on their partners. Fluorine then lies where chlorine should be and chlorine where fluorine should be, two red rings with the right letters.")
def tries(c):
    page(c, FULL, 2.3)
    mol, xyz, names = ready()
    where = {s: xyz[names.index(s)] for s in names}
    v = (-28, 14, 0.7)
    shown(c, (mol, xyz), (*v, (2.2, 3.0)))
    shown(c, (mol, xyz * [-1, 1, 1]), (28, 14, 0.7, (6.4, 3.0)))
    c.segment((4.3, 1.1), (4.3, 5.2), color=MIRROR, width=1.6, dash="dashed")
    across = np.cross(where["H"], where["Br"])                                  # the picture in the plane of H, C and Br: these three stay
    over = xyz @ mirror(across).T
    assert all(np.linalg.norm(over[names.index(s)] - where[s]) < 1e-6 for s in ("C", "H", "Br"))
    assert np.linalg.norm(over[names.index("F")] - where["F"]) > 1.5 and np.linalg.norm(over[names.index("Cl")] - where["Cl"]) > 1.5
    view, more = (*v, (11.0, 3.0)), []
    for s in ("F", "Cl"):
        p, _ = _spot(where[s], *view)
        c.circle(p, 0.44, color=RED, width=1.6, dash="dashed")
        way = np.array((0.7, 0.7)) if s == "F" else np.array(p) - np.array(view[3])            # the letter F stands free of bromine
        q = np.array(p) + 0.72 * way / np.linalg.norm(way)
        more.append((9, lambda q=q, s=s: elements.atom(c, tuple(q), s, 0.2)))
    shown(c, (mol, over), view, more)
    c.arrow((8.1, 3.0), (8.9, 3.0), color="ink", width=1.4)
    for x, words in ((2.2, "the molecule"), (6.4, "its picture"), (11.0, "laid over: F and Cl are wrong")):
        c.text((x, 0.4), words, size="small")
