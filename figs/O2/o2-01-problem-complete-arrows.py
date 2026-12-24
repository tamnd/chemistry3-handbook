"""O2, Chapter 1, fig:mov-problem-arrows. Three steps, each with one arrow too few."""

from _o2 import page
from _o2_01 import fewer, frame, say

from chb.figlib import FULL, figure, molecules

H = 1.45
THREE = (("methoxide-and-ethanal", 3, [0], 0.55), ("thioester-adduct-leaves", 4, [1], 5.35), ("hydroxide-and-acetone", 5, [0, 2], 9.2))


@figure("o2-01-problem-complete-arrows", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three steps. 1: a methoxide ion and ethanal, with an arrow from the lone pair of methoxide to the carbon atom of C=O. 2: a carbon atom with CH3, OH, O with a minus and SCH3, with an arrow from the C-S bond to sulfur. "
            "3: a hydroxide ion and acetone, with an arrow from the lone pair to an H atom and one from the double bond to oxygen.")
def arrows(c):
    page(c, FULL, H)
    for k, (name, pin, keep, x) in enumerate(THREE):
        rec = fewer(molecules.mechanism(f"mechanisms/{name}.yaml"), 1, keep=keep)
        frame(c, rec, 1, x, 1.4, pin=pin, bond=0.9)
        say(c, x - 0.4, 3.35, f"\\textbf{{{k + 1}}}", pos="right")
