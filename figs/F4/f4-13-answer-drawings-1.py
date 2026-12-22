"""F4, Chapter 13, fig:wor-answer-one. The drawings of the molecules in the rows 1 to 44 of the milestone that give no drawing."""

from _f4_sixty import board
from _f4_world import page

from chb.figlib import FULL, figure

COLOURS = "real"
ROWS = [[(1, 0.7), (20, 0.8), (25, 1), (27, 1.1), (28, 0.8), (29, 0.8)], [(30, 0.9), (31, 1.2), (33, 0.9), (35, 1.1), (38, 0.8)],
        [(34, 1.35), (40, 1.3), (43, 1), (44, 0.8)], [(36, 1)]]


@figure("f4-13-answer-drawings-1", size=(FULL, 2.85), aspect="auto", kind="structure",
        alt="Sixteen panels with skeletal formulas: water, carbon dioxide, butane, 2,2,4-trimethylpentane, ethene, ethanol, propan-2-ol, "
            "glycerol, ethanoic acid, lactic acid, acetone, citric acid, cinnamaldehyde with E, the S form of carvone, toluene and stearic acid.")
def answer_drawings_1(c):
    page(c, FULL, 2.85)
    board(c, ROWS, high=(1.6, 1.6, 2.35, 1.35))
