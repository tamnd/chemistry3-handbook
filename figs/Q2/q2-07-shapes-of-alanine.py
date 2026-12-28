"""Q2, Chapter 7, fig:cnf-shapes. The nine valleys of GFN2-xTB. Data: data/Q2/alanine-shapes, shapes.csv and cheap.csv."""
from _q2_07 import CHEAP, FULL, GREY, figure, num, page, with_bonds, words

NAME = {4: "I", 2: "IIa", 1: "II", 3: "III"}


@figure("q2-07-shapes-of-alanine", size=(FULL, 3.6), aspect="auto", kind="molecule-3d",
        alt="Nine shapes of alanine as balls and sticks in three rows, with their energies in kJ/mol: shape 4 with 0.0, 3 with 4.9, 8 with 5.3, 7 with 8.5, 1 with 10.3, 2 with 12.6, 5 with 13.1, 10 with 25.5 and 9 with 33.2. Dashed lines join hydrogen atoms with the oxygen or nitrogen atom that holds them.")
def nine(c):
    page(c, FULL, 3.6)
    order = sorted((s for s in CHEAP if s not in (6, 11)), key=lambda s: CHEAP[s][1])
    assert order == [4, 3, 8, 7, 1, 2, 5, 10, 9]
    for i, s in enumerate(order):
        x, y = 2.3 + 4.45 * (i % 3), 7.6 - 3.0 * (i // 3)
        with_bonds(c, s, (x, y + 0.1), scale=0.62, width=1.1)
        words(c, x, y - 1.35, f"{s}" + (f" ({NAME[s]})" if s in NAME else "") + f": {num(CHEAP[s][1])} kJ/mol", color=GREY if s in (9, 10) else "ink")
