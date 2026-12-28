"""E3, Chapter 9, fig:nos-twins. The two hands of carvone with a mirror between them."""

from _e3_09 import FULL, SMELL, W, figure, molecules, np, page, tint, words
from chb import molecule as mole
from chb.figlib import models

COLOURS = "real"


def turned(xyz, about, tilt):
    """The places after a turn about the upright axis and a tilt about the axis to the right, in degrees."""
    a, b = np.radians(about), np.radians(tilt)
    up = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
    over = np.array([[1, 0, 0], [0, np.cos(b), -np.sin(b)], [0, np.sin(b), np.cos(b)]])
    return xyz @ up.T @ over.T


@figure("e3-09-mirror-twins-smell", size=(FULL, 2.5), aspect="auto", kind="molecule-3d",
        alt="A model of the carvone of spearmint at the left and its mirror image, the carvone of caraway, at the right of an upright "
            "mirror. All atoms and bonds are the same, and the branch that points to the left in one points to the right in the other.")
def twins(c):
    page(c, FULL, 2.45)
    r, s = molecules.structure("structures/carvone-r.yaml"), molecules.structure("structures/carvone-s.yaml")
    _, at = mole.solid(r)
    at = np.array(at)
    heavy = at[: len(r.atoms)]
    at = at - heavy.mean(axis=0)
    _, _, v = np.linalg.svd(heavy - heavy.mean(axis=0))
    xyz = turned(at @ (v * np.sign(np.linalg.det(v))).T, 20, -30)
    m = W / 2
    models.molecule(c, r, scale=0.6, at=(m - 3.1, 3.6), xyz=xyz)
    models.molecule(c, s, scale=0.6, at=(m + 3.1, 3.6), xyz=xyz * (-1, 1, 1))
    c.path([(m - 0.05, 1.1), (m + 0.05, 1.1), (m + 0.05, 5.9), (m - 0.05, 5.9)], closed=True, fill=tint("accent", 0.7), color="muted", width=0.6)
    words(c, m, 0.65, "mirror", color="mutedtext")
    for x, plant, letter in ((m - 3.1, "spearmint", "R"), (m + 3.1, "caraway", "S")):
        words(c, x, 0.65, plant, color=SMELL)
        words(c, x, 0.25, rf"(\emph{{{letter}}})-carvone", color="mutedtext")
