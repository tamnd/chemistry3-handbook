"""O2, Chapter 1, fig:mov-leave. Move L: the methoxide ion leaves the addition product of methyl acetate and hydroxide."""

from _o2 import CENTRE, IN, MOVES, OUT, SAY, move, page
from _o2_01 import frame, say

from chb.figlib import FULL, figure, molecules

H = 1.5
M = molecules.mechanism("mechanisms/hydroxide-and-methyl-ethanoate.yaml")


@figure("o2-01-move-leave", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="A carbon atom with four single bonds, to a CH3 group, to OH, to an oxygen atom with a minus and to an OCH3 group in brown. One curved arrow goes from a lone pair of the oxygen atom with the minus into its bond to carbon, a second one from the bond to OCH3 to the oxygen atom of this group. The arrow with the letter L leads to acetic acid and a methoxide ion.")
def step(c):
    page(c, FULL, H)
    y = 1.75
    _, x = frame(c, M, 2, 1.3, y, pin=4, bond=1.0, shade=[(OUT, 6, 7)], letters=(4, 7))
    x += 0.4
    move(c, "L", x + 0.65, y + 0.75, r=0.27)
    molecules.reaction_arrow(c, (x, y + 0.1), "->", 1.3)
    say(c, x + 0.65, y - 0.4, SAY["L"], MOVES["L"])
    frame(c, M, 3, x + 1.75, y, pin=4, bond=1.0, shade=[(OUT, 6, 7)], new=[], letters=(4, 7), arrows=False)
