"""E1, Chapter 13, fig:cla-eighteen-smiles. Twenty faces, eighteen of them with a smile."""

from _e1 import page
from _e1_13 import note
from _e1_13b import NO, YES, face

from chb.figlib import FULL, figure


@figure("e1-13-eighteen-smiles", size=(FULL, 1.45), kind="drawing",
        alt="Twenty faces in two rows of ten. Eighteen are teal and smile. The last two of the second row are white with a straight mouth.")
def faces(c):
    page(c, FULL, 1.45)
    for k in range(20):
        face(c, 0.95 + 1.285 * (k % 10), 2.95 - 1.15 * (k // 10), 0.47, k < 18)
    note(c, 0.5, 0.6, "18 say: smoother", colour=YES)
    note(c, 12.95, 0.6, "2 say: not smoother", "left", NO)
