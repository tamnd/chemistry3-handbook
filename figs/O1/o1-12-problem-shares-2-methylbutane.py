"""O1, Chapter 12, fig:rad-problem-shares. 2-Methylbutane with all its hydrogens and a letter for each carbon place."""

import math
from dataclasses import replace

from _o1_12 import mol, page, put, words

from chb.figlib import FULL, figure, molecules

H = 1.95
# the index of the carbon in the record, its letter, and the angle at which the letter stands beside it
LETTERS = ((3, "a", 75), (4, "a", 45), (2, "b", 90), (1, "c", 270), (0, "d", 165))


def turned():
    """The molecule with its hydrogens. The two outer ones of the lower carbon hang down a little, away from the end d."""
    m = mol("2-methylbutane").with_hydrogens((1, 2, 3, 4, 5))
    xy = [tuple(p) for p in m.xy]
    low = min(range(5), key=lambda i: xy[i][1])
    for k in m._near(low):
        dx, dy = xy[k][0] - xy[low][0], xy[k][1] - xy[low][1]
        if m.atoms[k].symbol == "H" and abs(dx) > 0.5:
            r = math.hypot(dx, dy)
            xy[k] = (xy[low][0] + math.copysign(r * math.cos(math.radians(30)), dx), xy[low][1] - r * 0.5)
    return replace(m, xy=type(m.xy)(xy))


@figure("o1-12-problem-shares-2-methylbutane", size=(FULL, H), aspect="auto", kind="drawing",
        alt="2-Methylbutane with all its hydrogen atoms. Two carbon atoms with three hydrogens each have the letter a. The carbon between them, with one "
            "hydrogen, has the letter b. The next one, with two hydrogens, has the letter c, and the end, with three hydrogens, has the letter d.")
def problem_shares(c):
    page(c, FULL, H)
    d = put(c, lambda cc, p: molecules.skeletal(cc, turned(), p, bond=1.2, letters="all"), 3.4, 2.5)
    for i, letter, angle in LETTERS:
        a = math.radians(angle)
        words(c, d.at[i][0] + 0.48 * math.cos(a), d.at[i][1] + 0.48 * math.sin(a), letter, "accent")
