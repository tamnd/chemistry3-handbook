"""M1, Chapter 12, fig:rop-norbornene. A ring of six in a boat under a bridge of one carbon atom."""

from _m1_12 import FULL, GREY, figure, models, np, page, shape, solid, words

WIDE = 0.8 * FULL


@figure("m1-12-norbornene", size=(WIDE, 1.85), kind="molecule-3d",
        alt="Left, the formula of norbornene, a ring of six carbon atoms with one double bond and a bridge of one carbon atom. Right, a ball and stick model, in which the ring of six is a boat and the bridge stands above it.")
def f(c):
    page(c, WIDE, 1.85)
    shape(c, "norbornene", 2.4, 2.6, bond=0.85)
    mol, _, xyz = solid("norbornene")
    models.molecule(c, mol, turn=35, tilt=14, scale=0.62, at=(7.6, 2.5), xyz=np.stack([xyz[:, 0], -xyz[:, 2], xyz[:, 1]], axis=1))
    words(c, 2.4, 0.45, "the formula", GREY)
    words(c, 7.6, 0.45, "the bridge is above", GREY)
