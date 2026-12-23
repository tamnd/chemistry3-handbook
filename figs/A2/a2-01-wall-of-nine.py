"""A2, Chapter 1, fig:clu-wall. The nine molecules with the formula C3H6O, with the numbers of ex:clu-nine."""

from _a2 import page
from _a2_01 import NAMES, record
from _a2_evidence import board, suspect

from chb.figlib import FULL, figure

H = 3.5


@figure("a2-01-wall-of-nine", size=(FULL, H), aspect="auto", kind="structure",
        alt="Nine cards with skeletal formulas: 1 propanal, 2 propanone, 3 prop-1-en-1-ol, 4 prop-1-en-2-ol, 5 prop-2-en-1-ol, 6 methoxyethene, 7 cyclopropanol, 8 oxetane, 9 "
            "2-methyloxirane.")
def wall(c):
    page(c, FULL, H)
    board(c, 0.05, 0.05, 13.41, 8.84)
    for n, name in NAMES.items():
        k = n - 1
        suspect(c, record(n), 2.35 + 4.38 * (k % 3), 7.4 - 2.92 * (k // 3), 4.1, 2.7, name, n, bond=0.7, pinned=True, lift=-0.05)
