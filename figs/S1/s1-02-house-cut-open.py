"""S1, Chapter 2, fig:mat-house. The opening: a house that is cut open, with things of nine materials."""

from _s1 import page
from _s1_02 import house

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-02-house-cut-open", size=(FULL, 3.6), kind="drawing",
        alt="A house that is cut open, with four rooms. In the kitchen are a table, a chair, a shelf with a plate, a teapot and a jar, a cup, a drinking glass, a pan, a wooden "
            "spoon and a bucket. In the hall are a door, a shirt, boots, a stone and a watering can. In the living room are a ball, a sofa, a lamp, a sheet on the wall, a small "
            "table and a book. In the bedroom are a bed, a pillow, a boat of paper, a bowl, a duck and a towel. Teddy looks out of the roof.")
def house_cut_open(c):
    page(c, FULL, 3.6)
    house(c)
