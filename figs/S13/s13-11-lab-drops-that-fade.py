"""S13, Chapter 11, fig:fam-lab-drops-that-fade. The things of the home lab: one bowl, four cups with vitamin water, two syringes."""

from _s13 import page
from _s13_11 import cup

from chb.figlib import FULL, figure

VITAMIN = (0.5, 1.0, 1.5, 2.0)
BROWN, FAINT = "#C98A3A", "#F7EBC6"


def syringe(c, x, y, colour, words):
    """A syringe with no needle, tip down, with its tip at (x, y)."""
    c.path([(x - 0.28, y + 0.35), (x + 0.28, y + 0.35), (x + 0.28, y + 1.9), (x - 0.28, y + 1.9)], closed=True, color="ink", width=1.0, fill="white")
    c.path([(x - 0.26, y + 0.37), (x + 0.26, y + 0.37), (x + 0.26, y + 1.3), (x - 0.26, y + 1.3)], closed=True, color=None, fill=colour)
    c.path([(x - 0.08, y), (x + 0.08, y), (x + 0.08, y + 0.35), (x - 0.08, y + 0.35)], closed=True, color="ink", width=0.8, fill=colour)
    c.segment((x, y + 1.3), (x, y + 2.35), color="ink", width=1.6)
    c.segment((x - 0.25, y + 2.35), (x + 0.25, y + 2.35), color="ink", width=1.6)
    c.text((x, y + 2.75), words, pos="center", size="footnotesize")


@figure("s13-11-lab-drops-that-fade", size=(FULL, 2.35), kind="drawing",
        alt="On the left stands a wide bowl with a yellow-brown liquid, iodine water. Beside it a syringe with no needle. On the right stand four small open cups with 0.5, 1, 1.5 and 2 millilitres of vitamin water. A drop "
            "falls from the syringe into the first cup, and the liquid in the cup stays almost colourless.")
def lab(c):
    page(c, FULL, 2.35)
    cup(c, 1.9, 1.35, 2.9, 1.5, 0.6, BROWN)
    c.text((1.9, 0.9), "iodine water, 30 mL", pos="center", size="footnotesize")
    c.text((1.9, 0.45), "one bowl, and no second", pos="center", size="footnotesize", color="mutedtext")
    syringe(c, 5.0, 3.0, BROWN, "no needle")
    c.circle((5.0, 2.7), 0.07, color=BROWN, fill=BROWN, width=0.4)
    for k, ml in enumerate(VITAMIN):
        x = 5.0 + 2.35 * k
        cup(c, x, 1.35, 1.5, 1.2, 0.18 + 0.2 * ml, FAINT if k == 0 else "#EFF6FF")
        c.label((x, 0.9), rf"{ml:g}\ \mathrm{{mL}}", pos="center", size="footnotesize")
    c.text((8.5, 0.45), "vitamin water: 1 mL holds 1 mg", pos="center", size="footnotesize", color="mutedtext")
