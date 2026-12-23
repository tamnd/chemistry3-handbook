"""E1, Chapter 13, fig:cla-no-sign. A dish liquid and a shampoo with nearly the same washing substance, under two laws."""

from _e1 import page
from _e1_13 import BACK_SIDE, CAN, PLUM, note
from _e1_ideas import box, link
from _e1_label import pack
from _e1_signs import pictogram

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("e1-13-no-sign-does-not-mean-safe", size=(FULL, 2.9), kind="graph",
        alt="Two backs of packs. The dish liquid has ranges for its washing substances, the exclamation mark, and the words Warning, irritates the eyes, but no "
            "full list. The shampoo has a full list that begins with water and a washing substance, no red sign, and the words keep out of the eyes. Under them: one "
            "washing substance, two laws.")
def backs(c):
    page(c, FULL, 2.9)
    pack(c, 0.9, 2.0, 5.0, 5.1, "dish liquid", ("anionic surfactants", "from 5 to 15 percent"), colour=CAN, head="It contains:", marks=(0,))
    pictogram(c, 2.05, 3.8, 0.85, "GHS07")
    note(c, 3.15, 4.0, ["Warning:", "irritates the eyes"])
    pack(c, 7.55, 2.0, 5.0, 5.1, "shampoo", ("Aqua, Sodium Laureth", "Sulfate, Glycerin, Parfum,", "Sodium Chloride"), colour=PLUM, marks=(0,))
    note(c, 7.75, 3.6, ["Keep out of the eyes."])
    note(c, 7.75, 3.0, "no red sign", colour="mutedtext")
    b = box(c, 6.73, 0.75, 6.4, 0.8, "nearly the same washing substance", colour=BACK_SIDE, strong=True)
    link(c, (3.4, 2.0, 5.0, 0.02), b)
    link(c, (10.05, 2.0, 5.0, 0.02), b)
