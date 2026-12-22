"""F4, Chapter 5, fig:ske-branches. Three molecules as skeletons and as models. The first two have one formula."""

from _f4_skel import page, skeleton, sticks

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
THREE = ((2.2, molecules.structure("structures/butane.yaml"), r"\mathrm{C_4H_{10}}", 0, 0),
         (6.5, molecules.structure("structures/2-methylpropane.yaml"), r"\mathrm{C_4H_{10}}", 0, 0),
         (11.0, molecules.structure("structures/2-2-4-trimethylpentane.yaml"), r"\mathrm{C_8H_{18}}", 0, 0))
assert [m.formula for _, m, *_ in THREE] == ["C4H10", "C4H10", "C8H18"]


@figure("f4-05-branch-gallery", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="Butane, 2-methylpropane and 2,2,4-trimethylpentane, each as a skeleton and below it as a model with balls and sticks. "
            "Butane is a zigzag of three lines. 2-Methylpropane has three lines that meet in one point. Both are C4H10. "
            "2,2,4-Trimethylpentane, C8H18, has a chain of five carbons, two branches on its second carbon and one on its fourth.")
def branch_gallery(c):
    page(c, FULL, 2.35)
    for x, mol, tex, turn, tilt in THREE:
        skeleton(c, mol, (x, 4.9))
        sticks(c, mol, (x, 2.55), scale=0.52, turn=turn, tilt=tilt)
        c.text((x, 0.85), r"\strut " + mol.name)
        c.label((x, 0.35), tex, pos="center")
