"""A1, Chapter 13, fig:ubg-check-bone. The bones for the acid in a vinegar, and one without a name."""

from _a1_13 import END, GLASS, IODINE, WRONG, bone, page, spine
from chb.figlib import FULL, figure

H = 2.6


@figure("a1-13-check-find-the-bone", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A long arrow leads to the box acid in vinegar. The base has the small bones its standard, scatter of the runs and gas from the air. The end point has the pale pink and the last drop. "
            "The glass has the pipette and the burette. The fourth large bone has a question mark and no small bones.")
def bones(c):
    page(c, FULL, H)
    y = 3.3
    spine(c, 0.3, 10.6, y, ("acid in", "vinegar"))
    bone(c, 5.0, y, "the base", IODINE, ("its standard", "scatter of the runs", "gas from the air"), high=2.35, arm=2.9)
    bone(c, 10.0, y, "end point", END, ("the pale pink", "the last drop"), high=2.35, arm=2.9)
    bone(c, 5.0, y, "glass", GLASS, ("the pipette", "the burette"), up=False, high=2.35, arm=2.9)
    bone(c, 10.0, y, "?", WRONG, up=False, high=2.35, wide=1.2, dash=True)
