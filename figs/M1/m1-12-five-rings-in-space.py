"""M1, Chapter 12, fig:rop-five-in-space. Models of the five rings with one double bond and the angle at the double bond."""

from _m1_12 import CYCLENE, FULL, GREY, figure, models, page, ring_angle, solid, words

SEEN = {3: 63, 4: 94, 5: 112, 6: 123, 8: 125}


@figure("m1-12-five-rings-in-space", size=(FULL, 1.75), kind="molecule-3d",
        alt="Five ball and stick models of rings with 3, 4, 5, 6 and 8 carbon atoms and one double bond. The angles at the double bond are 63, 94, 112, 123 and 125 degrees.")
def f(c):
    page(c, FULL, 1.75)
    for (n, name), x in zip(CYCLENE.items(), (1.2, 3.35, 5.75, 8.5, 11.8), strict=True):
        mol, full, xyz = solid(name)
        assert round(ring_angle(full, xyz)) == SEEN[n], ring_angle(full, xyz)
        models.molecule(c, mol, turn=0, tilt=35, scale=0.47, at=(x, 2.8), xyz=xyz)
        words(c, x, 0.85, f"{SEEN[n]}°")
        words(c, x, 0.4, f"{n} atoms", GREY)
