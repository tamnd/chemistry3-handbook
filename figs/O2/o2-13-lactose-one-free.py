"""O2, Chapter 13, fig:sug-lactose. Lactose as two flat rings: the door of galactose is locked, the door of glucose is open."""

from _o2_13 import BETA, CENTRE, OUT, door, page, pair, say

from chb.figlib import FULL, figure

H = 2.1


@figure("o2-13-lactose-one-free", size=(FULL, H), aspect="auto", kind="structure",
        alt="Lactose. At the left a ring of galactose, at the right a ring of glucose that is turned over. An oxygen atom above joins carbon 1 of galactose with carbon 4 of glucose. A closed lock stands beside carbon 1 of galactose, and an open lock beside carbon 1 of glucose, which has an OH.")
def lactose(c):
    page(c, FULL, H)
    a, b, o = pair(c, 4.78, 2.75, "lactose", 1.15, 1.6, OUT, numbers=True, right={"colours": {1: BETA}})
    door(c, a, True, dx=0.42, dy=-0.1)
    door(c, b, False, dx=0.62, dy=0.05)
    say(c, 4.78, 0.4, "galactose, locked", OUT)
    say(c, b.o[0], 0.4, "glucose, with a free door", CENTRE)
