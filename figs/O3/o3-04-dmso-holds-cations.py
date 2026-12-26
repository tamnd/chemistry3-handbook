"""O3, Chapter 4, fig:sup-dmso-cations. Dimethyl sulfoxide around a sodium ion and around a chloride ion."""

from _o3_04 import POOR, RICH, around, ball, charge, cluster, page, sulfoxide, words

from chb.figlib import FULL, figure

H = 2.85


@figure("o3-04-dmso-holds-cations", size=(FULL, H), kind="molecule-3d",
        alt="Two pictures of balls and sticks. On the left four molecules of dimethyl sulfoxide turn their oxygen atoms to a sodium ion and stand near. On the right three "
            "molecules stand around a chloride ion with their methyl groups toward it and their oxygen atoms turned away.")
def two_ions(c):
    page(c, FULL, H)
    s = 0.47
    cluster(c, [ball("Na+")] + [sulfoxide((0, 0, 0), u, 2.35, True, 40 + 70 * k) for k, u in enumerate(around(4, 45))], (3.3, 4.0), s, tilt=8)
    charge(c, 3.72, 4.0, plus=True)
    cluster(c, [ball("Cl-")] + [sulfoxide((0, 0, 0), u, 3.75, False, 90 * k) for k, u in enumerate(around(3, 90))], (10.0, 3.45), s, tilt=8)
    charge(c, 10.42, 3.45)
    words(c, 3.3, 0.7, "the oxygen atoms come near", POOR)
    words(c, 3.3, 0.25, "to the plus", POOR)
    words(c, 10.0, 0.7, "only C$-$H is near the minus,", RICH)
    words(c, 10.0, 0.25, "and no OH", RICH)
