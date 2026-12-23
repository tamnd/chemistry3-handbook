"""S1, Chapter 2, fig:mat-hunt-chart. The empty picture graph of the hunt: a box for each card."""

from _s1 import Art, box, page
from _s1_02 import NINE, rows

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-02-lab-hunt-chart", size=(FULL, 3.5), kind="drawing",
        alt="A page to fill in, with nine rows. In front of each row are a piece of a material and its name: wood, metal, plastic, glass, pottery, paper, cloth, rubber, stone. Behind each name are ten empty "
            "boxes.")
def lab_hunt_chart(c):
    page(c, FULL, 3.5)
    Art(c).shape(box(0.05, 0.05, 13.41, 8.84, 0.3), "#FFF6E3", "#C9B99C", 1.0)
    rows(c, 0.4, 8.28, None, NINE, dx=0.95, dy=0.96, side=0.78, empty=10)
