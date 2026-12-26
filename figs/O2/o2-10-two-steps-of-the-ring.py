"""O2, Chapter 10, fig:dir-two-steps. Bromine and benzene with the helper FeBr3, in two steps with curved arrows."""

from _o2 import page, state
from _o2_10 import GREY, group, say

from chb.figlib import FULL, figure, molecules

H = 2.35
B = 0.72


def helper(c, p):
    """The helper that holds a bromine atom at p: a dotted line and its letters."""
    c.segment(p + (0.32, 0.0), p + (0.75, 0.0), color=GREY, width=1.0, dash="dotted")
    group(c, p + (0.98, 0.0), "FeBr3")


@figure("o2-10-two-steps-of-the-ring", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two steps with curved arrows. Step 1: an arrow leads from a double bond of benzene to the first bromine atom of Br2, and a second arrow from the bond between the two bromine atoms to the second one, which FeBr3 holds. "
            "Then the ion has H and Br on one carbon atom and a plus beside it. Step 2: an arrow from the held bromide ion to H, and one from the bond C-H into the ring. At the end there are bromobenzene, HBr and FeBr3.")
def steps(c):
    page(c, FULL, H)
    m = molecules.mechanism("mechanisms/benzene-and-bromine.yaml")
    y = 3.1
    _, one = state(c, m, 1, 0.1, y, bond=B, pairs=(7, 8))
    helper(c, one(8))
    c.path([(4.25, 2.6), (4.8, 2.6)], color="ink", width=0.8, arrow="->")
    say(c, 4.5, 2.95, "step 1")
    _, two = state(c, m, 2, 4.95, y, bond=B, pairs=(7, 8))
    helper(c, two(8) + (0.1, 0.0))
    c.path([(8.7, 2.6), (9.25, 2.6)], color="ink", width=0.8, arrow="->")
    say(c, 8.97, 2.95, "step 2")
    state(c, m, 3, 9.4, y, bond=B, pairs=())
    group(c, (11.65, 2.2), "+")
    group(c, (12.05, 2.2), "FeBr3")
    say(c, 1.95, 0.45, "the ring gives a pair")
    say(c, 6.75, 0.45, "the ion: four bonds at one carbon atom")
    say(c, 11.2, 0.45, "a ring again")
