"""B1, Chapter 11, fig:lip-phospholipid. A phospholipid with its four parts, and its sign."""

from _b1 import page
from _b1_11 import GREY, HEAD, TAIL, Phospholipid, heading, lipid, say
from chb.figlib import FULL, figure

H = 2.95


@figure("b1-11-head-and-two-tails", size=(FULL, H), kind="structure",
        alt="The formula of a phospholipid that lies on its side. Left, in green, the head: a nitrogen atom with a plus and three methyl groups, two carbon atoms and a phosphate group with a minus. In the middle glycerol with two ester groups. Right, in ochre, two tails: the upper one straight with 16 carbon atoms, the lower one with 18 and a bend at a double bond. Far right the sign: a green disc with two lines, one of them bent.")
def f(c):
    page(c, FULL, H)
    m = Phospholipid(c, (3.35, 4.35), b=0.42, tail=TAIL, head=HEAD)
    y = 6.75
    for x0, x1, name, ink in ((0.25, 2.4, "head", HEAD), (2.6, 4.0, "joint", "ink"), (4.2, 9.6, "tails", TAIL)):
        c.path([(x0, y - 0.12), (x0, y), (x1, y), (x1, y - 0.12)], color=ink, width=1.0)
        heading(c, (x0 + x1) / 2, y + 0.33, name, ink)
    say(c, m.p[0] - 0.1, 2.75, "phosphate", HEAD)
    say(c, 0.2, 5.25, "nitrogen", HEAD, "right")
    say(c, 2.42, 5.2, "glycerol", GREY)
    say(c, 6.6, 4.75, "straight, 16 carbon atoms", GREY)
    say(c, 5.0, 2.6, "with a bend,", GREY, "right")
    say(c, 5.0, 2.1, "18 carbon atoms", GREY, "right")
    c.segment((10.55, 0.6), (10.55, 7.1), color="light", width=0.8)
    heading(c, 12.0, 7.08, "the sign")
    lipid(c, (12.0, 5.55), -90, length=3.3, r=0.45, bend=0.6, soft=0.06, width=2.2, gap=0.5, seed=5)
    say(c, 12.0, 1.35, "one disc,", GREY)
    say(c, 12.0, 0.85, "two lines", GREY)
