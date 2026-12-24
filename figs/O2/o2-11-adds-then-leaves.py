"""O2, Chapter 11, fig:dzn-adds-then-leaves. Methoxide and 1-fluoro-4-nitrobenzene in two steps with curved arrows."""

from _o2 import page, state
from _o2_11 import say

from chb.figlib import FULL, figure, molecules

H = 2.65
B = 0.7


@figure("o2-11-adds-then-leaves", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two steps with curved arrows. Step 1: an arrow from the oxygen atom of methoxide to the carbon atom with fluorine, and a second arrow from a double bond of the ring to the carbon atom beside it. "
            "Then one carbon atom has both fluorine and OCH3, and the carbon atom beside it has a lone pair and a minus. Step 2: the pair goes back into the ring, and the pair of the bond C-F goes to fluorine. "
            "At the end the ring has OCH3, fluoride is free, and the nitro group is where it was.")
def steps(c):
    page(c, FULL, H)
    m = molecules.mechanism("mechanisms/methoxide-and-1-fluoro-4-nitrobenzene.yaml")
    y = 3.75
    state(c, m, 1, 0.15, y, bond=B, pairs=(7, 8))
    c.path([(3.65, 3.7), (4.3, 3.7)], color="ink", width=0.8, arrow="->")
    say(c, 3.97, 4.05, "step 1")
    state(c, m, 2, 4.7, y, bond=B, pairs=(2, 7, 8))
    c.path([(8.2, 3.7), (8.85, 3.7)], color="ink", width=0.8, arrow="->")
    say(c, 8.52, 4.05, "step 2")
    state(c, m, 3, 9.35, y, bond=B, pairs=(7, 8))
    say(c, 1.75, 0.4, "add: a pair comes in")
    say(c, 6.75, 0.4, "one atom has both guests")
    say(c, 11.3, 0.4, "leave: the calm is back")
