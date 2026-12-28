"""B3, Chapter 5, fig:dmg-family-tree. The answer: one change in the row of four and one in the last row."""

from _b3 import page
from _b3_05 import tree, words
from chb.figlib import FULL, figure


@figure("b3-05-problem-a-family-tree", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A tree of cells from one cell to sixteen in five rows. In the last row the cells 5 to 8 and the cell 14 are red. All other rows are drawn without colour and with question marks.")
def problem_a_family_tree(c):
    page(c, FULL, 2.2)
    if tree(c, 0.4, 1.0, 12.4, 3.6, {(2, 1), (4, 13)}, only_last=True) != 5:
        raise ValueError("five cells are changed")
    for k in range(16):
        words(c, 0.4 + 12.4 * (k + 0.5) / 16, 0.4, str(k + 1), colour="mutedtext")
