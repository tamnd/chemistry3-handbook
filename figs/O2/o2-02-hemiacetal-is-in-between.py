"""O2, Chapter 2, fig:add-hemiacetal. Ethanal, its hemiacetal with ethanol, and the acetal."""

from _o2_02 import CENTRE, FULL, NEW, OLD, both, figure, page, ring, say, sk

H = 2.2


@figure("o2-02-hemiacetal-is-in-between", size=(FULL, H), aspect="auto", kind="structure",
        alt="Ethanal, then its hemiacetal with one OH group and one OCH2CH3 group on the old carbon atom, then the acetal with two OCH2CH3 groups. The signs between them "
            "are double arrows. Over the first one stands ethanol comes in, over the second one ethanol comes in and water goes out. The old carbon atom has a teal ring. "
            "The numbers of single bonds to oxygen are 0, 2 and 2.")
def between(c):
    page(c, FULL, H)
    y = 3.35
    a = sk(c, "ethanal", 1.4, y, bond=0.68)
    both(c, (2.35, y), 1.1)
    b = sk(c, "1-ethoxyethanol", 5.45, y, bond=0.68)
    both(c, (7.75, y), 1.1)
    d = sk(c, "1-1-diethoxyethane", 10.5, y, bond=0.68)
    for m in (a, b, d):
        ring(c, m.atom(2), CENTRE, 0.17)
    ring(c, (b.atom(3)[0] + 0.12, b.atom(3)[1]), OLD, 0.36)
    ring(c, b.atom(4), NEW)
    ring(c, d.atom(3), NEW)
    ring(c, d.atom(6), NEW)
    say(c, 2.9, y + 0.9, "ethanol", "in")
    say(c, 8.3, y + 0.9, "ethanol in,", "water out")
    for x, t, n in ((1.45, "the aldehyde", "one double bond"), (5.45, "the hemiacetal", "one OH and one OR"), (10.65, "the acetal", "two OR, no OH")):
        say(c, x, 0.9, t, n)
