"""S2, Chapter 10, fig:wtr-much-or-little. Two hoops: things with much water and things with little water."""

from _s2 import Art, apple, hoops, page
from _s2_01 import leaf
from _s2_10 import cucumber, pasta, paper, wood

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-10-much-or-little", size=(FULL, 3.2), kind="drawing",
        alt="Two hoops. In the hoop with the words much water are an apple, a cucumber and a green leaf. In the hoop with the words little water are dry "
            "pasta, a block of wood and two sheets of paper.")
def much_or_little(c):
    page(c, FULL, 3.2)
    hoops(c, [(3.45, 3.55, 3.3, 3.25), (10.0, 3.55, 3.3, 3.25)], ["much water", "little water"])
    apple(Art(c, (2.1, 3.75), 1.15))
    leaf(Art(c, (4.85, 3.35), 0.95), False)
    cucumber(Art(c, (3.45, 1.35), 1.35))
    pasta(Art(c, (8.55, 4.0), 1.15))
    paper(Art(c, (11.4, 3.75), 1.15))
    wood(Art(c, (9.75, 1.35), 1.35))
