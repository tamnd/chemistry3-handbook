"""E1, Chapter 13, fig:cla-list-of-a-soap. The names of an invented soap and the job of each."""

from _e1 import page
from _e1_13 import BACK_SIDE, CAN, FRONT, OCHRE, note
from _e1_label import pack

from chb.figlib import FULL, figure

JOBS = (("Sodium Palmate", "cleans: soap from palm oil", BACK_SIDE), ("Sodium Cocoate", "cleans: soap from coconut oil", BACK_SIDE),
        ("Aqua", "keeps the bar in shape: a little water", OCHRE), ("Glycerin", "holds water at the skin", CAN), ("Parfum", "smells nice", FRONT),
        ("Sodium Chloride", "keeps the bar in shape: makes it firm", OCHRE),
        ("Tetrasodium EDTA", "helps to clean: holds the calcium of hard water", BACK_SIDE), ("CI 77891", "looks nice: a white powder", FRONT))


@figure("e1-13-list-of-a-soap", size=(FULL, 2.35), kind="drawing",
        alt="A box of soap with eight ingredients, and beside each its job. Sodium Palmate and Sodium Cocoate clean. Aqua and Sodium Chloride keep "
            "the bar in shape. Glycerin holds water at the skin. Parfum smells nice. Tetrasodium EDTA holds the calcium of hard water. CI 77891 is a "
            "white powder and looks nice.")
def soap(c):
    page(c, FULL, 2.35)
    ends = pack(c, 0.2, 0.25, 4.3, 5.35, "Meadow, soap", tuple(n for n, _, _ in JOBS))
    for (_, end), (_, job, colour) in zip(ends, JOBS):
        c.segment((end[0] + 0.1, end[1]), (end[0] + 0.75, end[1]), color=colour, width=1.0)
        c.circle((end[0] + 0.95, end[1]), 0.12, color=colour, width=0.6, fill=colour)
        note(c, end[0] + 1.25, end[1], job, colour=colour)
