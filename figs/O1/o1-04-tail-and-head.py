"""O1, Chapter 4, fig:psh-tail-and-head. One arrow, large, with the sentence that each of its ends says."""

from _o1 import POOR, RICH
from _o1_04 import bubble, page, ring, state, step

from chb.figlib import FULL, figure

H = 1.6


@figure("o1-04-tail-and-head", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="A chloride ion and a carbon atom with three methyl groups and a plus sign. One curved arrow starts at a lone pair of "
            "chlorine and ends at carbon. The box at the tail says: here is a pair, it stands at chlorine now. The box at the head "
            "says: here is room, the pair will be a bond to carbon.")
def tail_and_head(c):
    page(c, FULL, H)
    m = step("chloride-and-tertiary-cation")
    d, at = state(c, m, 1, 4.4, 2.0, bond=1.2, letters=(1, 3, 4))
    cl, carbon = at(5), at(2)
    bubble(c, 0.15, 1.25, 3.4, 2.75, ["the tail: a pair", "is here now"], RICH)
    bubble(c, 9.75, 1.25, 13.2, 2.75, ["the head: here is", "room for it"], POOR)
    ring(c, cl, 0.52, RICH, dash="dashed")
    ring(c, carbon, 0.36, POOR, dash="dashed")
    c.path([(3.4, 2.0), (cl[0] - 0.56, cl[1])], color=RICH, width=0.8)
    c.path([(11.4, 2.75), (11.4, 3.55), (carbon[0] + 0.1, 3.55), (carbon[0] + 0.05, carbon[1] + 0.42)], color=POOR, width=0.8)
