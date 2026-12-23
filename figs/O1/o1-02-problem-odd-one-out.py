"""O1, Chapter 2, fig:drw-odd-one-out. A problem: four skeletons, and one of them is not an isomer of the others."""

from _o1_02 import page, record, skeleton
from chb.figlib import FULL, figure

H = 1.35
FOUR = (("A", "ethoxyethane", 1.9), ("B", "2-methylpropan-2-ol", 5.4), ("C", "oxolane", 8.3), ("D", "butan-2-ol", 11.5))


@figure("o1-02-problem-odd-one-out", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four skeletons. A is a zigzag of five places with O in the middle. B is one carbon atom with three lines and OH. C is a ring of five "
            "places, one of them O. D is a zigzag of four carbon atoms with OH on the second.")
def problem_odd(c):
    page(c, FULL, H)
    for letter, file, x in FOUR:
        b = skeleton(c, record(file), (x, 1.5), bond=0.75).box
        c.text((b[0] - 0.15, 2.95), rf"\textbf{{{letter}}}", color="accent")
