"""O2, Chapter 4, fig:gri-one-hand. Pyruvate and a hydride, in a flask and in the enzyme."""

from _o2 import CENTRE, IN, page
from _o2_04 import field, flat, go, hydride, plus, say, sk, slab

from chb.figlib import FULL, figure

H = 3.6
O, COO, ME = r"\mathrm{O}", r"\mathrm{COO^-}", r"\mathrm{CH_3}"


@figure("o2-04-lactate-one-hand", size=(FULL, H), kind="drawing",
        alt="Two rows. Above, in a flask, pyruvate lies flat, a hydride comes from above and one from below, and both hands of lactate are made, half and half. Below, in the enzyme, the ring of NADH lies "
            "over pyruvate and gives its hydride from above, a wall of the enzyme lies under it, and only L-lactate is made.")
def one_hand(c):
    page(c, FULL, H)
    field(c, 0.05, 4.65, 13.4, 9.1)
    field(c, 0.05, 0.05, 13.4, 4.5)
    say(c, 0.25, 8.75, "in a flask", "mutedtext", "right")
    say(c, 0.25, 4.15, "in the enzyme", "mutedtext", "right")
    x = 3.6
    for y in (6.8, 2.1):
        flat(c, x, y, O, ME, COO, long=1.05)
        hydride(c, x, y + 1.55) if y > 5 else None
        c.arrow((x, y + 1.32), (x, y + 0.9), color=IN, width=1.0)
    hydride(c, x, 5.05)
    c.arrow((x, 5.28), (x, 5.85), color=IN, width=1.0)
    slab(c, x + 0.1, 3.75, 3.4, 0.5, IN, "ring of NADH", lean=0.35)
    slab(c, x + 0.1, 0.65, 4.4, 0.5, CENTRE, "wall of the enzyme", lean=0.35)
    go(c, 6.0, 6.8, 1.2)
    go(c, 6.0, 2.1, 1.2)
    sk(c, "lactate-s", 8.8, 7.0, 0.7)
    plus(c, 10.3, 7.0)
    sk(c, "lactate-r", 11.85, 7.0, 0.7)
    say(c, 8.8, 5.2, "L-lactate, half", "ink")
    say(c, 11.85, 5.2, "D-lactate, half", "ink")
    sk(c, "lactate-s", 8.8, 2.3, 0.7)
    say(c, 8.8, 0.5, "L-lactate, all of it", "ink")
