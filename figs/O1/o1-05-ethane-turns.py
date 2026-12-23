"""O1, Chapter 5, fig:trn-ethane-turns. Ethane while its back half turns by 120°, in five moments, with the circle of each."""

from _o1_05 import ETHANE, circle, ethane, page, words

from chb.figlib import FULL, figure, models, molecules

COLOURS = "real"
H = 2.35


@figure("o1-05-ethane-turns", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Five models of ethane in a row, with the turn angle 0, 30, 60, 90 and 120 degrees. The left half stands still and "
            "the right half turns. Under each model is its Newman circle. At 0 and at 120 degrees the hydrogen atoms hide each "
            "other, and at 60 degrees each stands in a gap.")
def ethane_turns(c):
    page(c, FULL, H)
    mol = molecules.structure("structures/ethane.yaml")
    for k, angle in enumerate((0, 30, 60, 90, 120)):
        x = 1.35 + 2.69 * k
        models.molecule(c, mol, 38, 14, 0.62, (x, 4.6), xyz=ethane(angle))
        c.fixed = 0
        circle(c, (x, 1.95), *ETHANE, angle, reach=0.86, r=0.4)
        words(c, x, 0.4, rf"$\varphi = {angle}^\circ$")
