"""F4, Chapter 11, fig:han-carvone-pair. The two carvones face to face, with a mirror between them."""

from _f4_11 import in_space, lying, note, page

from chb.figlib import WIDE, figure, models, molecules, tint

COLOURS = "real"


@figure("f4-11-carvone-pair", size=(WIDE, 2.1), aspect="auto", kind="molecule-3d",
        alt="A model of (R)-carvone at the left and its mirror image, (S)-carvone, at the right of an upright mirror.")
def carvone_pair(c):
    page(c, WIDE, 2.1)
    r, s = molecules.structure("structures/carvone-r.yaml"), molecules.structure("structures/carvone-s.yaml")
    xyz = lying(r, turn=20, tilt=-30)
    m = 2.54 * WIDE / 2
    assert in_space(r, 5, xyz) == "R" and in_space(s, 5, xyz * (-1, 1, 1)) == "S"
    models.molecule(c, r, scale=0.55, at=(m - 2.65, 3.0), xyz=xyz)
    models.molecule(c, s, scale=0.55, at=(m + 2.65, 3.0), xyz=xyz * (-1, 1, 1))
    c.path([(m - 0.05, 0.75), (m + 0.05, 0.75), (m + 0.05, 5.1), (m - 0.05, 5.1)], closed=True, fill=tint("accent", 0.7), color="muted", width=0.6)
    note(c, (m - 2.65, 0.4), r"(\emph{R})-carvone", "ink")
    note(c, (m + 2.65, 0.4), r"(\emph{S})-carvone", "ink")
    note(c, (m, 0.4), "mirror")
