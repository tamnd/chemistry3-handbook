"""P7, Chapter 4, fig:lay-summary-map. The chapter in one picture."""

from _p7 import page
from _p7_ideas import box, link

from chb.figlib import FULL, figure


@figure("p7-04-summary-map", size=(FULL, 3.0), kind="map",
        alt="A map. A wall with a charge leads to the cloud, whose thickness is the Debye length, and to the hard layer, one molecule of water. Both lead to two in a row, where "
            "the smaller one decides. From there arrows go to three boxes with thick frames: a current that ends, a dip at zero charge, and a hundred farads in a gram of carbon.")
def summary(c):
    page(c, FULL, 3.0)
    wall = box(c, 2.0, 5.2, 3.3, 1.15, ["a charged wall", "in salt water"])
    cloud = box(c, 6.73, 6.35, 3.9, 1.15, ["the cloud: push and pull,", r"thickness $\lambda_\mathrm{D}$"])
    hard = box(c, 6.73, 4.05, 3.9, 1.15, ["the hard layer: one", "molecule of water"])
    both = box(c, 11.35, 5.2, 3.6, 1.15, ["two in a row: the", "smaller one decides"])
    link(c, wall, cloud)
    link(c, wall, hard)
    link(c, cloud, both)
    link(c, hard, both)
    ends = [box(c, x, 1.0, 3.9, 1.15, list(words), strong=True) for x, words in
            ((2.2, ("a current that ends", r"after a few times $RC$")), (6.73, ("a dip at the potential", "of zero charge")), (11.26, ("100 F in a gram", "of carbon")))]
    c.segment((11.35, 4.62), (11.35, 2.45), width=0.9)
    c.segment((2.2, 2.45), (11.35, 2.45), width=0.9)
    for b in ends:
        c.arrow((b[0], 2.45), (b[0], 1.62), width=0.9)
