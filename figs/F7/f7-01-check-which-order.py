"""F7, Chapter 1, fig:kal-which-order. Boron trifluoride and phosphorus pentafluoride from the side and along the axis."""

from _f7 import page

from chb.figlib import FULL, figure, models, molecules


@figure("f7-01-check-which-order", size=(FULL, 2.1), kind="molecule-3d",
        alt="Four pictures. Boron trifluoride from the side is a flat row, and along the axis it is a star with three fluorine atoms. Phosphorus pentafluoride from the side has one fluorine atom at the top, one at the bottom and three round the middle, and along the axis it is a star with three fluorine atoms too.")
def which(c):
    page(c, FULL, 2.1)
    for k, name in enumerate(("boron-trifluoride", "phosphorus-pentafluoride")):
        mol = molecules.structure(f"structures/{name}.yaml")
        for j, words in enumerate(("from the side", "along the axis")):
            at = (1.75 + 6.75 * k + 3.2 * j, 2.85)
            way = (30, 90) if j else (12, 14)
            models.molecule(c, mol, *way, scale=0.86, at=at)
            c.text((at[0], 0.35), words)
    c.segment((6.73, 0.3), (6.73, 5.0), color="light", width=0.8)
