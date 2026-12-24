"""O2, Chapter 1, fig:mov-take. Move H: the hydroxide ion takes a proton of ethanal."""

from _o2 import CENTRE, IN, MOVES, OUT, SAY, move, page
from _o2_01 import frame, say

from chb.figlib import FULL, figure, molecules

H = 1.4
M = molecules.mechanism("mechanisms/hydroxide-and-ethanal-proton.yaml")


@figure("o2-01-move-take-the-proton", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="The hydroxide ion in blue stands beside ethanal, whose H atom at the carbon beside C=O is drawn. Three curved arrows: from the lone pair of hydroxide to this H atom, from the C-H bond to the bond between the two carbon atoms, and from the double bond to oxygen. A sign of a balance with the letter H leads to water and the enolate ion with a C=C bond and a minus on oxygen.")
def step(c):
    page(c, FULL, H)
    y = 1.6
    _, x = frame(c, M, 1, 0.5, y, pin=5, bond=0.95, shade=[(IN, 2, 1), (MOVES["H"], 3)], letters=(4, 5))
    x += 0.4
    move(c, "H", x + 0.65, y + 0.75, r=0.27)
    molecules.reaction_arrow(c, (x, y + 0.1), "<=>", 1.3)
    say(c, x + 0.65, y - 0.4, "take H", MOVES["H"])
    frame(c, M, 2, x + 1.75, y, pin=5, bond=0.95, shade=[(IN, 1, 2, 3), (MOVES["H"], 3)], new=[], letters=(4, 5), arrows=False)
