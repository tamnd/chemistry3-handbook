"""F2, Chapter 5, fig:mak-why-not-in-the-flask. The same portion of salt in the neck of a flask, on its floor, and in a beaker with a rod."""

from _f2_05 import PALE, SALT, crumbs, flask, grains, liquid, rod, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("f2-05-why-not-in-the-flask", size=(FULL, 2.6), panels=3, kind="apparatus",
        alt="Three vessels with the same salt. In a, damp salt is a plug in the narrow neck of a flask. In b, the salt lies in a lump on the floor of the round belly, "
            "far from the neck. In c, the salt lies in a wide beaker, and a glass rod reaches it.")
def why_not(a, b, d):
    for c, words in ((a, "stuck in the neck"), (b, "a lump on the floor"), (d, "a rod reaches it")):
        c.view(-5.0, 5.0, -0.5, 14.6)
        c.caption = words
    flask(a, (0, 0), 100, volume=30, fill=PALE)
    r = 0.56
    a.path([(-r, 8.9), (-0.2, 8.6), (0.25, 8.75), (r, 8.4), (r, 10.4), (0.2, 10.9), (-0.15, 10.7), (-r, 11.3)], closed=True, fill=tint(SALT, 0.45), color=SALT, width=0.6)
    grains(a, [(-0.45, 11.8), (0.47, 11.3), (0.48, 12.2), (-0.47, 7.9), (0.3, 7.5), (0.1, 6.2)], r=0.09)
    flask(b, (0, 0), 100, volume=30, fill=PALE)
    crumbs(b, 0.1, 0.04, 2.2, 1.0)
    beaker = ch.glass.beaker(d, (0, 0), 100)
    liquid(d, beaker, 2.4, fill=PALE)
    crumbs(d, -0.7, 0.04, 2.2, 0.8)
    rod(d, (0.35, 0.4), (3.4, 10.6), 0.17)
