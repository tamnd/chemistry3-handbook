"""O1, Chapter 13, fig:oxy-two-halves. Two plans for 2-methoxy-2-methylpropane: one gives an alkene and the other gives the ether."""

from _o1_13 import RIGHT, WRONG, cross, hook, page, state, step, way, words

from chb.figlib import FULL, figure

H = 3.05
PLANS = (("methoxide-and-tertiary-bromide", 5.45, "crowded: the base takes a proton, and an alkene forms", WRONG),
         ("butoxide-tertiary-and-bromomethane", 1.5, "free: the pair comes from behind, and the ether forms", RIGHT))


@figure("o1-13-two-halves-of-an-ether", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two plans. Upper: methoxide takes a proton from a methyl group of 2-bromo-2-methylpropane, and 2-methylpropene, methanol and bromide form. Lower: the ion of "
            "2-methylpropan-2-ol comes to the carbon atom of bromomethane, and 2-methoxy-2-methylpropane and bromide form.")
def two_halves(c):
    page(c, FULL, H)
    for name, y, said, ink in PLANS:
        m = step(name)
        d, _ = state(c, m, 1, 0.9, y, bond=0.85)
        x = way(c, max(d.box[2] + 0.35, 6.0), y, 0.9)
        e, _ = state(c, m, 2, x + 0.4, y, bond=0.85)
        (cross if ink == WRONG else hook)(c, 0.4, y + 1.35, 0.2)
        words(c, 0.8, y + 1.35, said, ink, "right")
        assert e.box[2] < 13.4, e.box
    c.segment((0.2, 3.55), (13.2, 3.55), color="light", width=0.8)
