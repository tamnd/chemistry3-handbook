"""F4, Chapter 6, fig:dep-look-along. Butane from the side, with an eye at the end of the middle bond, and what the eye sees."""

from _f4_06 import butane, eye, from_the_side, page

from chb.figlib import FULL, figure, models, molecules

COLOURS = "real"


@figure("f4-06-look-along", size=(FULL, 1.95), aspect="auto", kind="molecule-3d",
        alt="At the left a model of butane from the side. The bond in the middle is level, and an eye looks along it from the "
            "left. At the right the same model as the eye sees it: the second carbon hides the third one, one end is above, "
            "and the other end is to the right of it.")
def look_along(c):
    page(c, FULL, 1.95, low=1.0)
    mol, xyz = molecules.structure("structures/butane.yaml"), butane(60)
    c.segment((1.35, 3.6), (8.4, 3.6), color="light", width=0.8, dash="dashed")
    models.molecule(c, mol, scale=1.0, at=(4.7, 3.6), xyz=from_the_side(xyz))
    eye(c, (1.0, 3.6), 0.3)
    models.molecule(c, mol, scale=1.0, at=(11.0, 3.6), xyz=xyz)
    c.text((4.7, 1.4), "from the side", color="mutedtext")
    c.text((11.0, 1.4), "what the eye sees", color="mutedtext")
