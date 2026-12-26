"""O2, Chapter 8, fig:mic-plus-moves. Propenal in three drawings, and its charge map beside that of propene. interactive/enone-map-turn turns the maps.

The charges of propenal are calculated in data/O2/propenal-charges and those of propene in data/O1/charges-o1, with the same program."""

from _o2_08 import FULL, door, figure, math, molecules, np, page, panel, piece, say, step
from _o2_charge import chargemap, charges, places, strip

H = 3.4
SLANT = 22                                               # degrees: from the far carbon atom up to the oxygen atom, as in the drawings


def laid(xyz, left, right, low):
    """The flat molecule, turned in its plane: the atom `left` at the left, `right` at the right and above it, and the atom `low` below their line."""
    p = np.asarray(xyz, float)
    p = p - p[left - 1]
    if p[right - 1][0] * p[low - 1][1] - p[right - 1][1] * p[low - 1][0] > 0:
        p[:, 1] = -p[:, 1]
    a = math.radians(SLANT) - math.atan2(p[right - 1][1], p[right - 1][0])
    return np.stack([p[:, 0] * math.cos(a) - p[:, 1] * math.sin(a), p[:, 0] * math.sin(a) + p[:, 1] * math.cos(a), p[:, 2]], axis=1)


PROPENAL = laid(places("propenal", "O2/propenal-charges"), 1, 4, 2)
PROPENE = laid(places("propene"), 3, 1, 2)


@figure("o2-08-plus-moves-two-carbons", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Top: propenal in three drawings with arrows of resonance between them. In the first one C=C and C=O have their pairs. In the second one oxygen has a minus and the C=O carbon a plus. "
            "In the third one the double bond stands between C1 and C2, and the plus is at the far carbon. Bottom: the skin of propene and the skin of propenal in colours. "
            "Propene is pale red over its C=C and nearly without colour elsewhere. Propenal is red at oxygen and blue on the side of the hydrogen atoms, also at the far end.")
def plus(c):
    page(c, FULL, H)
    s = step("propenal-three-drawings")
    for k, x in ((1, 2.2), (2, 6.73), (3, 11.26)):
        d, at = piece(c, s, k, x, 6.9, bond=1.1)
        if k == 2:
            door(c, at(1) + np.array([0.08, 0.06]), "near", r=0.43, words="")
        if k == 3:
            door(c, at(3) + np.array([-0.03, 0.06]), "far", r=0.48, words="")
        if k < 3:
            molecules.reaction_arrow(c, (x + 1.75, 6.9), "<->", 1.0)
    say(c, 2.2, 5.45, "the usual drawing")
    say(c, 6.73, 5.45, "plus at the near carbon")
    say(c, 11.26, 5.45, "plus at the far carbon")
    chargemap(c, molecules.structure("structures/propene.yaml"), charges("propene"), at=(3.4, 3.05), scale=0.52, xyz=PROPENE)
    chargemap(c, molecules.structure("structures/propenal.yaml"), charges("propenal", "O2/propenal-charges"), at=(9.9, 3.05), scale=0.52, xyz=PROPENAL)
    say(c, 3.4, 0.95, "propene")
    say(c, 9.9, 0.95, "propenal")
    strip(c, 5.0, 0.15, 3.4)
