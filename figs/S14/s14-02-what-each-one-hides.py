"""S14, Chapter 2, fig:giv-what-each-one-hides. A table: what each of the four drawings shows and hides."""

from _s14 import table
from _s14_02 import page

from chb.figlib import FULL, figure

ROWS = (("a flat net", "plus and minus take turns", "the floors above and below"),
        ("balls on sticks", "six neighbours for each ion", "the ions touch, and no stick is there"),
        ("balls that touch", "how large the ions are", "what is inside the block"),
        ("electrons counted", "10 for each plus, 18 for each minus", "the third direction"))


@figure("s14-02-what-each-one-hides", size=(FULL, 1.6), kind="drawing",
        alt="A table with four rows. The flat net shows that plus and minus take turns, and hides the floors above and below. Balls on sticks show six neighbours, and hide that the ions touch. "
            "Balls that touch show how large the ions are, and hide the inside. The counted electrons show 10 and 18, and hide the third direction.")
def what_each_one_hides(c):
    page(c, FULL, 1.6)
    table(c, 0.1, 3.95, (3.1, 4.85, 5.3), ROWS, heads=("the drawing", "it shows", "it hides"), high=0.78, head=0.66)
