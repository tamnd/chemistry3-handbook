"""M1, Chapter 14: a phenol gives a hydrogen atom to a peroxide radical."""

from _m1_14 import lines, page, scheme, way, words

from chb.figlib import FULL, figure

H = 3.0


@figure("m1-14-guard-takes-the-radical", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="A chain that ends in O, O and one electron stands left of a phenol with two bulky groups beside its OH group. Three half "
             "arrows: one electron from the oxygen radical and one from the O-H bond make the new O-H bond, and the other electron of the "
             "old bond stays on the oxygen atom of the phenol. After the arrow: the chain with an OOH group, and the phenol with one "
             "electron on its oxygen atom.")
def guard(c):
    page(c, FULL, H)
    name = "peroxyl-radical-and-hindered-phenol"
    d, at = scheme(c, name, 1, 0.3, 4.0, bond=0.7, rest=(1,), glow=(3,))
    x = way(c, d.box[2] + 0.2, 4.0, 0.8)
    e, to = scheme(c, name, 2, x + 0.25, 4.0, bond=0.7, rest=(1,), glow=(5,))
    lines(c, (d.box[0] + d.box[2]) / 2, 1.15, ("a peroxide radical", "meets the guard"))
    lines(c, (e.box[0] + e.box[2]) / 2, 1.15, ("the guard is", "a tame radical now"))
    words(c, 6.73, 0.3, "the wave: here the chain goes on", "mutedtext")
