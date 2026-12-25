"""O2, Chapter 13, fig:sug-honey-turn. Sucrose and its two halves in space. interactive/honey-jar-turn turns them."""

from _o2_13 import OUT, cut_sucrose, page, rings_round, say

from chb.figlib import FULL, figure, models

H = 2.75


@figure("o2-13-honey-jar-turn", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Three molecules as balls and sticks. Left, sucrose: a ring of six and a ring of five with one oxygen atom between them, which has a brown ring. Then glucose, a ring of six, and fructose, a ring of five. Each of the two has an OH at the place of the cut, and its oxygen atom has a brown ring.")
def honey(c):
    page(c, FULL, H)
    for (mol, mid, _), x, words in zip(cut_sucrose(), (2.95, 7.75, 11.75), ("sucrose", "glucose", "fructose"), strict=True):
        models.molecule(c, mol, -85, 35, 0.56, (x, 3.95))
        rings_round(c, mol, mid, -85, 35, 0.56, (x, 3.95), OUT)
        say(c, x, 0.8, words)
    say(c, 6.73, 0.28, "brown: the oxygen atom at the cut", OUT)
