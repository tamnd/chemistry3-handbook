"""O2, Chapter 4, fig:gri-one-place. One target by two ways: loss of water, and the ylide."""

from _o2 import RIGHT, page
from _o2_04 import field, go, halo, plus, say, sk

from chb.figlib import FULL, figure

H = 2.9


@figure("o2-04-alkene-in-one-place", size=(FULL, H), kind="structure",
        alt="Two rows. Above, 1-methylcyclohexan-1-ol loses water and gives mostly 1-methylcyclohexene, with the double bond in the ring, and little methylidenecyclohexane. Below, cyclohexanone and the "
            "ylide give only methylidenecyclohexane, with the double bond where the oxygen atom was, and triphenylphosphine oxide.")
def places(c):
    page(c, FULL, H)
    field(c, 0.05, 3.75, 13.4, 7.3)
    field(c, 0.05, 0.05, 13.4, 3.6)
    y = 5.7
    d = sk(c, "1-methylcyclohexan-1-ol", 1.6, y, 0.62)
    go(c, 3.2, y, 1.9, "loses water")
    d = sk(c, "1-methylcyclohexene", 6.4, y, 0.62)
    plus(c, 8.1, y)
    d = sk(c, "methylidenecyclohexane", 9.8, y, 0.62)
    halo(c, d.atom(1), RIGHT, 0.22)
    halo(c, d.atom(2), RIGHT, 0.22)
    say(c, 6.4, 4.1, "most of it", "mutedtext")
    say(c, 9.8, 4.1, "the target, little", "mutedtext")
    y = 2.0
    sk(c, "cyclohexanone", 1.3, y, 0.62)
    plus(c, 2.6, y)
    c.label((3.7, y), r"\mathrm{H_2C{=}PPh_3}", pos="center")
    go(c, 5.0, y, 1.3)
    d = sk(c, "methylidenecyclohexane", 7.5, y, 0.62)
    halo(c, d.atom(1), RIGHT, 0.22)
    halo(c, d.atom(2), RIGHT, 0.22)
    plus(c, 9.0, y)
    c.label((10.2, y), r"\mathrm{O{=}PPh_3}", pos="center")
    say(c, 7.5, 0.4, "the target, and no other alkene", "mutedtext")
