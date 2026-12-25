"""M1, Chapter 12, fig:rop-ring-of-lactide. L-Lactide in space: a boat with two flat ester groups. The still picture of interactive/ring-of-lactide."""

from _m1_12 import FULL, GREY, boat, figure, models, page, words

WIDE = 0.8 * FULL


@figure("m1-12-ring-of-lactide", size=(WIDE, 2.1), kind="molecule-3d",
        alt="A ball and stick model of L-lactide, seen from the side. The ring of six atoms is a boat. The two CH groups stand up at its ends, and the two flat ester groups are its sides.")
def f(c):
    page(c, WIDE, 2.1)
    mol, xyz = boat()
    models.molecule(c, mol, turn=20, tilt=20, scale=0.78, at=(5.4, 3.0), xyz=xyz)
    words(c, 5.4, 0.35, "a boat with two flat ester groups", GREY)
