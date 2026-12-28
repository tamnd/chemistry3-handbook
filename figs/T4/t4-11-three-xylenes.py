"""T4, Chapter 11, fig:btx-three-xylenes. The three isomers in space. On screen the interactive three-xylenes-turn."""

from _t4_11 import FULL, META, ORTHO, PARA, f, figure, molecule, page, words

from chb.figlib import models, molecules

H = 2.35


@figure("t4-11-three-xylenes", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Three molecules side by side as balls and sticks. In ortho-xylene two methyl groups are neighbours, in meta-xylene they are one apart, in para-xylene they stand opposite and the molecule is long and slim.")
def views(c):
    page(c, FULL, H)
    for k, (n, name, turn) in enumerate(((2, "ortho-xylene", 0), (3, "meta-xylene", 0), (4, "para-xylene", 0))):
        x = (2.1, 6.6, 11.3)[k]
        models.molecule(c, molecules.structure(f"structures/1-{n}-xylene.yaml"), turn, 35, scale=0.52, at=(x, 3.45))
        words(c, x, 0.75, name, colour=(ORTHO, META, PARA)[k])
