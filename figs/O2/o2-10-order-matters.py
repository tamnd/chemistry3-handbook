"""O2, Chapter 10, fig:dir-order. Bromine and a benzoyl group on benzene, in both orders."""

from _o2 import page
from _o2_10 import CENTRE, IN, OUT, Ring, arrow, benzoyl, say

from chb.figlib import FULL, figure

H = 3.4
B = 0.5


@figure("o2-10-order-matters", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two ways from benzene. The upper way: first bromine, then the benzoyl group; the product has them opposite each other. The lower way: first the benzoyl group, then bromine; the product has them two places apart.")
def order(c):
    page(c, FULL, H)
    Ring(c, 0.9, 4.3, B)
    arrow(c, (1.6, 4.9), (3.3, 6.2))
    say(c, 2.3, 6.0, "first Br", pos="left")
    arrow(c, (1.6, 3.7), (3.3, 2.4))
    say(c, 2.3, 2.6, "first", pos="left")
    say(c, 2.3, 2.15, "benzoyl", pos="left")
    r = Ring(c, 4.4, 6.0, B)
    r.guest(1, "Br", IN)
    arrow(c, (5.5, 6.2), (7.9, 6.2), "then benzoyl")
    r = Ring(c, 9.4, 5.7, B)
    r.guest(4, "Br", IN)
    benzoyl(c, r, 1, colour=OUT)
    say(c, 13.3, 5.6, "opposite", CENTRE, "left")
    c.segment((3.6, 4.15), (13.2, 4.15), color="light", width=0.8)
    r = Ring(c, 4.4, 1.6, B)
    benzoyl(c, r, 1, colour=OUT)
    arrow(c, (6.2, 1.9), (7.9, 1.9), "then Br")
    r = Ring(c, 9.4, 1.6, B)
    benzoyl(c, r, 1, colour=OUT)
    r.guest(3, "Br", IN)
    say(c, 13.3, 1.5, "two apart", CENTRE, "left")
    say(c, 9.4, 0.3, "the first one decides")
