"""S1, Chapter 10, fig:frm-problem-six-things. Problem: six things to sort into plant, animal and ground."""

from _s1 import page, thing
from _s1_10 import cards, jumper, shoe

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-10-problem-six-things", size=(FULL, 3.4), kind="drawing",
        alt="Six cards with numbers. One: a wooden chair. Two: a brown leather shoe. Three: a metal pan. Four: a red wool jumper. Five: a glass jar. Six: "
            "a cotton shirt.")
def problem_six_things(c):
    page(c, FULL, 3.4)
    u = cards(c, 3.4, "123456", per=3)
    thing(u[0], "chair", "wood")
    shoe(u[1].sub((0, 0.3)))
    thing(u[2].sub((-0.35, 0.45), 0.85), "pan", "metal")
    jumper(u[3])
    thing(u[4], "jar", "glass")
    thing(u[5], "shirt", "cloth")
