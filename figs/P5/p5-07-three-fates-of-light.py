"""P5, Chapter 7, fig:ram-three-fates. Light passes, goes to the side with its colour, or goes to the side changed."""

from _p5 import SHAKE, STRUT, molecule, page, photon

from chb.figlib import figure


@figure("p5-07-three-fates-of-light", size=(5.3, 2.7), kind="drawing",
        alt="Five waves come from the left to three molecules of nitrogen. Three waves go on to the right: nearly all pass. One wave with the same number of waves goes up: a small part, the same colour. One wave with fewer waves, in orange, goes down: a tiny part, another colour, and the molecule at its start has arrows for its dance.")
def fates(c):
    page(c, 5.3, 2.7)
    for y in (4.35, 3.4, 2.45):
        photon(c, (0.4, y), (3.3, y), waves=8)
        photon(c, (7.0, y), (10.2, y), waves=8)
    molecule(c, 5.2, 4.35, "N", "N", bond=0.8, angle=25)
    molecule(c, 6.0, 3.4, "N", "N", bond=0.8, angle=-60)
    molecule(c, 4.9, 2.45, "N", "N", bond=0.9, job="shake")
    photon(c, (5.75, 4.75), (8.1, 6.3), waves=7)
    photon(c, (5.6, 2.0), (8.0, 0.45), colour=SHAKE, waves=5, width=1.3)
    c.text((1.9, 5.0), STRUT + "from the lamp", size="small", color="mutedtext")
    c.text((10.35, 3.6), STRUT + "nearly all:", pos="right", gap=0)
    c.text((10.35, 3.18), STRUT + "it just passes", pos="right", gap=0)
    c.text((8.3, 6.3), STRUT + "a small part: the same colour", pos="right", gap=0)
    c.text((8.2, 0.75), STRUT + "a tiny part: another colour,", pos="right", gap=0, color=SHAKE)
    c.text((8.2, 0.33), STRUT + "less energy", pos="right", gap=0, color=SHAKE)
    c.text((4.6, 1.55), STRUT + "one step more", size="small", color=SHAKE, pos="left", gap=0)
