"""S13, Chapter 8, fig:men-question-marks-of-1869. The middle of the sheet of 1869, turned, in the signs of today."""

from _s13 import page
from _s13_08 import mass, slip

from chb.figlib import FULL, figure

ROWS = ((("Be", 2), ("B", 3), ("C", 4), ("N", 5), ("O", 6), ("F", 7)), (("Mg", 2), ("Al", 3), ("Si", 4), ("P", 5), ("S", 6), ("Cl", 7)),
        (("Zn", 2), ("68", 0), ("70", 0), ("As", 5), ("Se", 6), ("Br", 7)), (("Cd", 2), ("U", 0), ("Sn", 4), ("Sb", 5), ("Te", 6), ("I", 7)))


@figure("s13-08-question-marks-of-1869", size=(FULL, 3.0), kind="drawing",
        alt="Four rows of six slips. The first: Be 9.4, B 11, C 12, N 14, O 16, F 19. The second: Mg 24, Al 27.4, Si 28, P 31, S 32, Cl 35.5. The "
            "third: Zn 65.2, a question mark with 68, a question mark with 70, As 75, Se 79.4, Br 80. The fourth: Cd 112, U 116, Sn 118, "
            "Sb 122, Te 128 with a question mark, I 127.")
def marks(c):
    page(c, FULL, 3.0)
    for j, row in enumerate(ROWS):
        for k, (s, fam) in enumerate(row):
            x, y = 0.7 + 2.05 * k, 5.75 - 1.85 * j
            if s.isdigit():
                slip(c, x, y, "?", top=s, w=1.7, h=1.65, dash="dashed", width=1.8)
            else:
                slip(c, x, y, s, top=mass(s) + ("\\ ?" if s == "Te" else ""), w=1.7, h=1.65, family=fam or None)
