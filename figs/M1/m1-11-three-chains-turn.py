"""M1, Chapter 11, fig:tac-three-chains-turn. Three flat chains of polypropylene in space, turned a little about their long axis. The moving figure turns them. Hydrogen is left out."""

from _m1_11 import GREY, ball_chain, flat_atoms, page, words
from chb.figlib import FULL, figure


@figure("m1-11-three-chains-turn", size=(FULL, 3.3), aspect="auto", kind="molecule-3d",
        alt="Three chains of balls and sticks. On the upper one all large balls are on one side, on the middle one they change in turn, on the lower one there is no order.")
def three_chains_turn(c):
    page(c, FULL, 3.3)
    for y, word, title in ((6.95, "uuuuuu", "isotactic"), (4.4, "ududud", "syndiotactic"), (1.85, "uduudd", "atactic")):
        atoms, bonds = flat_atoms(word)
        ball_chain(c, atoms, bonds, (7.9, y - 0.15), turn=50, tilt=0, scale=0.62)
        words(c, 0.2, y, title, pos="right")
    words(c, 0.2, 0.45, "full: in front of the chain at the start, open: behind it", pos="right", colour=GREY)
