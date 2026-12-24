"""I2, Chapter 4, fig:cfs-faults. What the model gets right and what it gets wrong."""

from _i2 import cross, hook
from _i2_04 import page, panel

from chb.figlib import FULL, figure

RIGHT = ("six charges: two up, three down", "four corners: the other way round", "a tetrahedron: a smaller gap", "one gap explains several numbers")
WRONG = ("the order of the ligands", "the size of the gap", "ligands as points without electrons", "what holds the ligands")


@figure("i2-04-list-of-faults", size=(FULL, 1.8), aspect="auto", kind="drawing",
        alt="Two lists. With a hook: six charges, two up and three down; four corners, the other way round; a tetrahedron has a smaller gap; one gap explains several "
            "numbers. With a cross: the order of the ligands; the size of the gap; ligands as points without electrons; what holds the ligands.")
def list_of_faults(c):
    page(c, FULL, 1.8)
    for x, title, rows, mark in ((0.1, "the pattern: right", RIGHT, hook), (6.8, "the reason: wrong", WRONG, cross)):
        panel(c, x, 0.1, x + 6.55, 4.45, title)
        for k, line in enumerate(rows):
            y = 3.35 - 0.83 * k
            mark(c, x + 0.4, y, 0.13)
            c.text((x + 0.75, y), r"\strut " + line, pos="right", gap=0)
