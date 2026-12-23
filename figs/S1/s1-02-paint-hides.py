"""S1, Chapter 2, fig:mat-paint-hides. A red spoon: where the paint has gone, the wood looks out."""

from _s1 import Art, ground, page, person, table, teddy
from _s1_02 import painted_spoon

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-02-paint-hides", size=(FULL, 2.4), kind="drawing",
        alt="A large red spoon lies on a table. At its tip and at the end of its handle the red paint has gone, and brown wood with lines looks out. Mai and Teddy stand behind the table and "
            "look at it.")
def paint_hides(c):
    page(c, FULL, 2.4)
    ground(c, 0.05, 0.05, 13.41, 6.05)
    person(c, "mai", (4.0, 0.3), 0.72, left=(-1.5, 3.0), right=(1.5, 3.0), look=(0.5, -1.2), legs=False)
    teddy(c, (9.3, 1.5), 0.72, left=(-1.5, 1.2), right=(1.5, 1.2), mood="o", legs=False)
    table(c, 0.5, 12.96, 2.6, 2.0)
    painted_spoon(Art(c, (3.3, 1.55), 1.6))
