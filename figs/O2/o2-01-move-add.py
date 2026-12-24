"""O2, Chapter 1, fig:mov-add. Move A: the hydroxide ion and methanal."""

from _o2 import CENTRE, IN, MOVES, OUT, SAY, move, page
from _o2_01 import frame, say

from chb.figlib import FULL, figure, molecules

H = 1.4
M = molecules.mechanism("mechanisms/hydroxide-and-methanal.yaml")


@figure("o2-01-move-add", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="The hydroxide ion in blue stands beside methanal. One curved arrow goes from its lone pair to the carbon atom, and a second one from the double bond to oxygen. A sign of a balance with the letter A leads to the product: carbon has four single bonds, one of them to OH, and the upper oxygen atom has three lone pairs and a minus.")
def step(c):
    page(c, FULL, H)
    y = 1.45
    _, x = frame(c, M, 1, 1.6, y, pin=3, bond=1.0, shade=[(IN, 2, 1)], letters=(3,))
    x += 0.4
    move(c, "A", x + 0.65, y + 0.75, r=0.27)
    molecules.reaction_arrow(c, (x, y + 0.1), "<=>", 1.3)
    say(c, x + 0.65, y - 0.4, SAY["A"], MOVES["A"])
    frame(c, M, 2, x + 1.75, y, pin=3, bond=1.0, shade=[(IN, 2, 1)], new=[(2, 3, IN)], letters=(3,), arrows=False)
