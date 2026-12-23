"""O1, Chapter 12, fig:rad-problem-shares. 2-Methylbutane with all its hydrogens and a letter for each carbon place."""

import math

from _o1_12 import page, put, skeletal, words

from chb.figlib import FULL, figure

H = 1.95
# the index of the carbon in the record, its letter, and the angle at which the letter stands beside it
LETTERS = ((3, "a", 75), (4, "a", 45), (2, "b", 90), (1, "c", 270), (0, "d", 165))


@figure("o1-12-problem-shares-2-methylbutane", size=(FULL, H), aspect="auto", kind="drawing",
        alt="2-Methylbutane with all its hydrogen atoms. Two carbon atoms with three hydrogens each have the letter a. The carbon between them, with one "
            "hydrogen, has the letter b. The next one, with two hydrogens, has the letter c, and the end, with three hydrogens, has the letter d.")
def problem_shares(c):
    page(c, FULL, H)
    d = put(c, lambda cc, p: skeletal(cc, "2-methylbutane", p, bond=1.2, h=(1, 2, 3, 4, 5), letters="all"), 3.4, 2.5)
    for i, letter, angle in LETTERS:
        a = math.radians(angle)
        words(c, d.at[i][0] + 0.48 * math.cos(a), d.at[i][1] + 0.48 * math.sin(a), letter, "accent")
