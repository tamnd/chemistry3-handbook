"""S1, Chapter 3, fig:fee-hand-in-a-box. The opening: Sam feels something in a box, and he cannot see it."""

from _s1 import Art, ground, page, person, table, teddy
from _s1_03 import carton, cover

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-03-hand-in-a-box", size=(FULL, 3.2), kind="drawing",
        alt="Sam stands behind a table. One hand of his is in a box of cardboard, under a violet towel that lies over the box. He looks up and wonders. The grandfather stands beside "
            "him and smiles. Teddy sits on the table and looks at the box.")
def hand_in_a_box(c):
    page(c, FULL, 3.2)
    ground(c, 0.05, 0.05, 13.41, 8.08)
    person(c, "grandfather", (11.0, 0.1), 0.9, left=(-0.95, 2.6), right=(0.95, 2.4), look=(-1, -0.4))
    person(c, "sam", (4.15, 0.1), 0.9, left=(-1.05, 2.6), right=(2.7, 3.25), mood="o", look=(0.4, 1.2))
    table(c, 0.3, 13.1, 2.55, depth=1.35, leg=0.05)
    b = Art(c, (7.4, 1.65), 1.1)
    carton(b, front=False)
    carton(b, back=False)
    cover(b)
    teddy(c, (1.6, 1.6), 0.5, left=(-1.5, 1.0), right=(1.6, 2.1))
