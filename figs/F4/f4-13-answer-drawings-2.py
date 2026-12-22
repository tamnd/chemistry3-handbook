"""F4, Chapter 13, fig:wor-answer-two. The drawings of the molecules in the rows 46 to 60 of the milestone that give no drawing."""

from _f4_sixty import board
from _f4_world import page

from chb.figlib import FULL, figure

COLOURS = "real"
ROWS = [[(46, 1.2), (47, 1), (48, 1.1), (49, 1.2)], [(50, 1.4), (52, 1), (53, 1)], [(57, 1), (58, 1.6), (60, 0.8)]]


@figure("f4-13-answer-drawings-2", size=(FULL, 2.65), aspect="auto", kind="structure",
        alt="Ten panels with skeletal formulas: sodium benzoate as two ions, salicylic acid, aspirin, paracetamol, ibuprofen, theobromine, "
            "nicotinic acid, L-alanine with its wedge, monosodium glutamate as two ions, and urea.")
def answer_drawings_2(c):
    page(c, FULL, 2.65)
    board(c, ROWS, high=2.15)
