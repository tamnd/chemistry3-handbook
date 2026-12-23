"""O1, Chapter 11, fig:cjg-carotene. Beta-carotene in space from two sides: the still picture of the moving figure."""

from _o1_11 import mol, page, words

from chb.figlib import FULL, figure, models

H = 2.4
COLOURS = "real"


@figure("o1-11-carotene-turn", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="The forty carbon atoms of beta-carotene as balls and sticks, twice. From the front, a long gently waved chain with a ring at each end. From "
            "the edge, the chain is a thin flat band and only the rings stand out of it.")
def carotene(c):
    page(c, FULL, H)
    m = mol("beta-carotene")
    for y, tilt, text in ((4.45, 0, "from the front"), (1.75, 90, "from the edge")):
        models.molecule(c, m, turn=0, tilt=tilt, scale=0.4, at=(6.73, y), hydrogens=False)
        words(c, 0.2, y + 1.1 if tilt == 0 else y - 1.3, text, "mutedtext", "right")
