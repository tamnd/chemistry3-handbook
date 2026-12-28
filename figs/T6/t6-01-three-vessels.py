"""T6, Chapter 1, section 1. The three ideal vessels, cut open."""

from _t6 import GREY, TANK, TUBE, page, panel, words
from _t6_01 import FULL, figure
from _vessels import batch, tank, tube

H = 2.75


@figure("t6-01-three-vessels", size=(FULL, H), kind="apparatus",
        alt="The three ideal vessels, cut open and not to scale. A batch is a pot with a stirrer and no pipes. A stirred tank has a pipe in and a pipe out and one pale colour everywhere. A tube has a strong colour at its inlet that fades along the way to the outlet.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 3.7, 6.85, "Batch", GREY)
    batch(c, 1.9, 2.5, w=2.0, h=2.1)
    words(c, 1.9, 1.05, ["fill, wait, empty", "the mixture changes", "with time"])
    panel(c, 3.85, 0.1, 8.35, 6.85, "Stirred tank", TANK)
    tank(c, 6.0, 2.5, w=2.1, h=2.1, reach=0.8)
    words(c, 6.1, 1.05, ["in and out all the time", "one mixture", "everywhere"])
    panel(c, 8.5, 0.1, 13.35, 6.85, "Tube", TUBE)
    tube(c, 9.35, 3.6, length=3.1, h=0.8, reach=0.45)
    words(c, 10.95, 1.05, ["in and out all the time", "the mixture changes", "along the way"])
