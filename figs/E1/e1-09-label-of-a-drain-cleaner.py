"""E1, Chapter 9, fig:scl-label. The back of an invented drain cleaner."""

from _e1 import page
from _e1_ghs import pictogram
from _e1_label import pack

from chb.figlib import FULL, figure

COLOURS = "real"                       # the pictogram is red, white and black in the law
RED = "#BE123C"


@figure("e1-09-label-of-a-drain-cleaner", size=(FULL, 2.75), kind="drawing",
        alt="A closed bottle of an invented drain cleaner with its label: contains sodium hydroxide, danger, causes severe skin burns and eye "
            "damage, keep out of reach of children, the pictogram of a hand and a metal under a liquid. Five lines go to notes at the right.")
def label(c):
    page(c, FULL, 2.75)
    lines = ("Contains sodium hydroxide", "DANGER", "Causes severe skin burns", "and eye damage.", "Keep out of reach of children.", "Wear gloves and eye protection.")
    ends = pack(c, 0.1, 0.1, 6.0, 5.6, "Drain cleaner", lines, colour=RED, head="", kind="bottle", marks=(1,))
    pictogram(c, 1.2, 1.05, 0.72, "GHS05")
    c.text((3.1, 6.5), "a cap that is hard for a child to turn", pos="center")
    notes = ((ends[0][1], 4.75, "what is in it: a strong base"), (ends[1][1], 3.85, "the stronger of the two signal words"), (ends[2][1], 2.95, "what it does, in one sentence"),
             (ends[5][1], 1.75, "what you wear, before it is opened"), ((1.95, 1.05), 0.75, "the picture: it eats skin and metal"))
    for p, h, words in notes:
        c.segment((p[0] + (0.05 if p[0] > 3 else 0), p[1]), (7.2, h), color="muted", width=0.7)
        c.text((7.3, h), words, pos="right", gap=0)
