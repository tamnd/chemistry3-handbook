"""Q2, Chapter 3, fig:bas-check-star. Five tasks for the check question."""
from _q2_03 import FULL, figure, page, printed


@figure("q2-03-check-star-or-plus", size=(FULL * 0.85, 1.85), kind="drawing",
        alt="A table of five tasks with a set. The angle of ammonia in 6-31G. The energy of the extra electron of a chlorine atom in cc-pVTZ. The length of the C-C bond of ethane in def2-TZVP. The answer of water to an electric field in cc-pVTZ. The binding of two water molecules in 6-31G.")
def tasks(c):
    page(c, FULL * 0.85, 1.85)
    body = [("angle of ammonia", "6-31G"), ("extra electron of a chlorine atom", "cc-pVTZ"), ("C-C bond of ethane", "def2-TZVP"), ("answer of water to a field", "cc-pVTZ"), ("a pair of water molecules", "6-31G")]
    printed(c, 0.1, 4.6, (8.0, 3.2), ("the number that you need", "set"), body, step=0.74, left=(0,))
