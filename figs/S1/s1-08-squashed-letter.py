"""S1, Chapter 8, fig:bnd-squashed-letter. The opening: Mai has got a letter, and it is a ball."""

from _s1 import Art, ground, page, person, table, teddy
from _s1_08 import paper_ball

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-08-squashed-letter", size=(FULL, 2.2), kind="story",
        alt="On a table lies a ball of squashed white paper with a stamp on it. Mai stands on the left and looks at it with an open mouth. Teddy sits on the right.")
def squashed_letter(c):
    page(c, FULL, 2.2)
    ground(c, 0.05, 0.05, 13.41, 5.54, floor=1.3)
    person(c, "mai", (2.9, 0.4), 0.66, left=(-1.05, 1.9), right=(1.5, 2.55), mood="o", look=(1, -0.6))
    table(c, 4.5, 10.3, 2.35, 0.8, leg=0.45)
    paper_ball(Art(c, (7.4, 1.8)), 1.25, 0.6, stamp=True)
    teddy(c, (11.6, 0.6), 0.62, mood="o")
