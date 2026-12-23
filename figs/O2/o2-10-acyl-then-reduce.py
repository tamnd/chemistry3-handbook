"""O2, Chapter 10, fig:dir-acyl-then-reduce. The direct way gives the wrong chain; the way over the ketone keeps it."""

from _o2 import cross, page
from _o2_10 import CENTRE, IN, OUT, Ring, arrow, chain, say, umbrella

from chb.figlib import FULL, figure

H = 2.9
B = 0.55


@figure("o2-10-acyl-then-reduce", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two ways from benzene. The upper one, with an alkyl cation, leads to the ring with C(CH3)3 and has a cross. The lower one, with an acyl cation, leads to a ketone with four carbon atoms in its chain, numbered 1 to 4, and after a reduction to the ring with the same chain.")
def ways(c):
    page(c, FULL, H)
    Ring(c, 1.0, 3.55, B)
    arrow(c, (1.8, 4.1), (3.2, 5.2))
    say(c, 2.2, 5.15, "alkyl", pos="left")
    arrow(c, (1.8, 3.0), (3.2, 2.0))
    say(c, 2.2, 2.05, "acyl", pos="left")
    r = Ring(c, 4.4, 5.3, B)
    umbrella(c, r, 1, OUT, 1.3)
    cross(c, 5.6, 5.0, 0.2)
    say(c, 6.1, 5.0, "the chain has changed", pos="right")
    c.segment((3.7, 3.75), (13.2, 3.75), color="light", width=0.8)
    r = Ring(c, 4.4, 1.3, B)
    q = chain(c, r, 1, 1, True, CENTRE, 1.3)
    m = q + B * r.unit(2)
    for p, n, d in ((q, 1, (0.1, -0.26)), (m, 2, (0.26, -0.18)), (m + B * r.unit(1), 3, (0.0, 0.24)), (m + B * r.unit(3), 4, (0.24, -0.1))):
        c.text(p + d, str(n), color=IN)
    arrow(c, (6.6, 1.6), (8.4, 1.6), "a reduction")
    r = Ring(c, 9.6, 1.3, B)
    chain(c, r, 1, 1, False, CENTRE, 1.3)
    say(c, 11.0, 1.3, "the chain is whole", pos="right")
