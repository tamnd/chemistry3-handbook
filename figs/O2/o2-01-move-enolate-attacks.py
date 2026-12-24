"""O2, Chapter 1, fig:mov-enolate. Move E: the enolate of ethanal and methanal."""

from _o2 import CENTRE, IN, MOVES, OUT, SAY, move, page
from _o2_01 import frame, say

from chb.figlib import FULL, figure, molecules

H = 1.5
M = molecules.mechanism("mechanisms/ethenolate-and-methanal.yaml")


@figure("o2-01-move-enolate-attacks", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="The enolate ion of ethanal on the left and methanal on the right. Three curved arrows: from the oxygen atom with the minus into its bond to carbon, from the C=C bond to the carbon atom of methanal, and from the C=O bond of methanal to its oxygen atom. A sign of a balance with the letter E leads to a chain in which the new C-C bond is thick and blue, C=O is back, and the other oxygen atom has a minus.")
def step(c):
    page(c, FULL, H)
    y = 1.75
    _, x = frame(c, M, 1, 1.7, y, pin=2, bond=0.95, shade=[], letters=())
    x += 0.4
    move(c, "E", x + 0.65, y + 0.75, r=0.27)
    molecules.reaction_arrow(c, (x, y + 0.1), "<=>", 1.3)
    say(c, x + 0.65, y - 0.4, "attack", MOVES["E"])
    frame(c, M, 2, x + 1.75, y, pin=2, bond=0.95, shade=[], new=[(3, 4, IN)], letters=(), arrows=False)
