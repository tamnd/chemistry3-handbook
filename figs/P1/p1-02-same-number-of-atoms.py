"""P1, Chapter 2, fig:mol-same-number-of-atoms. Equal numbers of hydrogen and carbon atoms, and the ratio of masses."""

from _p1_02 import ATOM

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

NUMBERS = (1, 4, 25)


@figure("p1-02-same-number-of-atoms", size=(FULL, 3.4), kind="particles",
        alt="Two rows of three boxes. The upper boxes have 1, 4 and 25 hydrogen atoms, with the masses 1.008, 4.032 and "
            "25.200 u. The lower boxes have 1, 4 and 25 carbon atoms, with 12.011, 48.044 and 300.275 u. In each "
            "column the lower mass is 11.92 times the upper one.")
def same_number(c):
    for j, symbol in enumerate(("H", "C")):
        y = 4.6 * (1 - j)
        c.text((-0.3, y + 1.6), {"H": "hydrogen", "C": "carbon"}[symbol], pos="left")
        for i, n in enumerate(NUMBERS):
            x, side = 4.6 * i, round(n ** 0.5)
            c.polygon([(x, y), (x + 3.4, y), (x + 3.4, y + 3.4), (x, y + 3.4)], color="muted", width=0.7)
            for k in range(n):
                p = (x + 1.7 + 0.64 * (k % side - (side - 1) / 2), y + 1.7 + 0.64 * (k // side - (side - 1) / 2))
                ch.atom(c, p, symbol, r=0.2 if symbol == "H" else 0.29, show="mark")
            c.text((x + 1.7, y - 0.45), f"{n * ATOM[symbol]:.3f} u")
    for i, n in enumerate(NUMBERS):
        assert round(n * ATOM["C"] / (n * ATOM["H"]), 2) == 11.92
        c.text((4.6 * i + 1.7, -1.25), f"{n} and {n}: ratio 11.92")
