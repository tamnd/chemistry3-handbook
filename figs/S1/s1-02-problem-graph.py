"""S1, Chapter 2, fig:mat-problem-graph. Problem: the rows of Mai, with ten cards."""

from _s1 import Art, box, page
from _s1_02 import rows

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-02-problem-graph", size=(FULL, 1.75), kind="drawing",
        alt="A picture graph with four rows. Wood has four boxes, cloth has three boxes, paper has two boxes, and glass has one box.")
def problem_graph(c):
    page(c, FULL, 1.75)
    Art(c).shape(box(0.05, 0.05, 13.41, 4.4, 0.3), "#FFF6E3", "#C9B99C", 1.0)
    rows(c, 1.6, 3.75, (4, 3, 2, 1), ("wood", "cloth", "paper", "glass"), dx=1.1, dy=1.02, side=0.85)
