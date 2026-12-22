"""F4, Chapter 11, fig:han-tie. (R)-Limonene: two arms of the ring are equal in two spheres, and the third decides."""

from _f4_11 import badge, letter, page, ranked, tournament
from _f4_skel import skeleton

from chb.figlib import FULL, figure, molecules

COLOURS = "real"


@figure("f4-11-limonene-tie", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="The skeletal formula of limonene with the ranks beside the four neighbours of its centre, and a table with four rows. All three "
            "carbon atoms are equal in the first sphere. In the second, the group outside the ring has C, C, C and rank 1, and both arms of "
            "the ring have C, H, H. In the third, the arm toward the double bond has C, C, H and rank 2, the other has C, H, H and rank 3.")
def limonene_tie(c):
    page(c, FULL, 1.75)
    mol = molecules.structure("structures/limonene-r.yaml")
    four = ranked(mol, 5)
    assert letter(mol, 5) == "R" and [x.index and x.index + 1 for x in four] == [8, 4, 6, None]
    d = skeleton(c, mol, (2.0, 2.2), 0.82)
    for n, atom, dx, dy in ((1, 8, 0.0, 0.0), (2, 4, 0, 0), (3, 6, 0, 0)):
        p = d.atom(atom)
        badge(c, (p[0] + OFF[n][0], p[1] + OFF[n][1]), n)
    tournament(c, (4.6, 3.1), four, ("outside the ring", "toward C=C", "other arm", "H"), step=(1.35, 1.6, 1.7), start=2.6)


OFF = {1: (0.05, -0.33), 2: (0.0, 0.3), 3: (-0.28, -0.12)}
