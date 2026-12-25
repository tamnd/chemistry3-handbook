"""M1, Chapter 11, fig:tac-helix. The isotactic chain as a helix, computed from bonds of 1.54 angstrom, an angle of 114 degrees and turns of 180 and 60 degrees. Three units make one round of 6.5 angstrom. Right: the same chain along its axis."""

from _m1_11 import GREY, THREE, ball_chain, helix_atoms, page, words
from chb.figlib import FULL, figure


@figure("m1-11-helix-of-three", size=(FULL, 3.1), aspect="auto", kind="molecule-3d",
        alt="Left: a chain that winds, with large blue balls on its outside, and a mark of six and a half angstrom over three units. Right: the chain from its end is a triangle with a blue ball at each corner.")
def helix_of_three(c):
    page(c, FULL, 3.1)
    atoms, bonds, _ = helix_atoms(8)
    at = ball_chain(c, atoms, bonds, (4.75, 4.3), turn=25, tilt=0, scale=0.44)
    blue = [p for p, (kind, _) in zip(at, atoms, strict=True) if kind == "u"]
    a, b = blue[1][0], blue[4][0]
    for x in (a, b):
        c.segment((x, 1.75), (x, 6.6), color=GREY, width=0.8, dash="dashed")
    c.arrow(((a + b) / 2, 1.95), (a, 1.95), color=THREE)
    c.arrow(((a + b) / 2, 1.95), (b, 1.95), color=THREE)
    words(c, (a + b) / 2, 1.45, "6.5 Å, three units", colour=THREE)
    words(c, 4.75, 0.45, "from the side", colour=GREY)
    c.segment((9.75, 0.3), (9.75, 7.5), color="light", width=0.8)
    ball_chain(c, atoms, bonds, (11.6, 4.3), turn=25, tilt=90, scale=0.5)
    words(c, 11.6, 0.45, "along the axis", colour=GREY)
