"""A1, Chapter 13, fig:ubg-bones. The bones of the vitamin C in a tablet: four large ones, and the causes that act through them."""

from _a1_13 import END, GLASS, IODINE, REPEATS, bone, page, spine
from chb.figlib import FULL, figure

H = 2.95


@figure("a1-13-bones-of-a-result", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A long arrow leads to the box vitamin C in a tablet. Four large bones end on it. Iodine has the small bones salt, scatter of the runs, glass of the comparison and time. End point has cloudy liquid and the eye. "
            "Glass has flask, pipette and burette. Repeats have the tablets, the last drop and the scale.")
def bones(c):
    page(c, FULL, H)
    y = 3.75
    spine(c, 0.3, 10.6, y, ("vitamin C", "in a tablet"))
    bone(c, 5.0, y, "iodine", IODINE, ("the salt", "scatter of the runs", "glass of the comparison", "the time"), high=2.75, arm=3.35)
    bone(c, 10.0, y, "end point", END, ("the liquid is cloudy", "the eye of the person"), high=2.75, arm=3.05)
    bone(c, 5.0, y, "glass", GLASS, ("the flask", "the pipette", "the marks of the burette"), up=False, high=2.75, arm=3.35)
    bone(c, 10.0, y, "repeats", REPEATS, ("the tablets", "the last drop", "the scale"), up=False, high=2.75, arm=3.05)
