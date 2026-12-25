"""M1, Chapter 1, fig:btl-problem-which-unit. Three brackets for the chain of a drink bottle, and one of them is wrong."""

from _m1_01 import LEAN, Strip, page, words

from chb.figlib import FULL, figure

UNITS = {"P": ["C", "C", "O", "CO", "P", "CO", "O"], "Q": ["P", "CO", "O", "C", "C", "O", "CO"], "R": ["O", "C", "C", "O", "CO", "P", "CO", "O"]}


@figure("m1-01-problem-which-unit", size=(FULL, 2.9), kind="structure",
        alt="Three brackets. P holds CH2, CH2, O, CO, a ring, CO, O. Q holds a ring, CO, O, CH2, CH2, O, CO. R holds O, CH2, CH2, O, CO, a ring, CO, O.")
def three(c):
    page(c, FULL, 2.9)
    for (name, unit), (x, y) in zip(UNITS.items(), ((3.6, 5.6), (10.2, 5.6), (6.73, 1.9)), strict=True):
        s = Strip(c, unit, x, y, bond=0.62, turn=LEAN, centre=True)
        x0, y0, _, y1 = s.bracket(0, len(unit), "n", pad=0.28)
        words(c, x0 - 0.75, (y0 + y1) / 2 + 0.7, name, "accent")
