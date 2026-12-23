"""S1, Chapter 2, fig:mat-find-the-material. The house, with the wooden things bright. The moving figure changes the material."""

from _s1 import page
from _s1_02 import house

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-02-find-the-material", size=(FULL, 3.6), kind="drawing",
        alt="The house from the start of the chapter, very pale. Only the things of wood are bright: in the kitchen a shelf, a spoon, a table and a chair, in the hall a door, in the living room "
            "a small table, and in the bedroom a bed.")
def find_the_material(c):
    page(c, FULL, 3.6)
    house(c, bright="wood")
