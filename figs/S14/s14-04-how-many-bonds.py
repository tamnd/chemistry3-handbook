"""S14, Chapter 4, fig:shr-how-many-bonds. The first two rows of the table, with the number of bonds in small molecules."""

from _s14_04 import MARK, OUTER, page, symbol, words
from chb.figlib import FILL, FULL, figure, tint

COLOURS = "real"
BONDS = {"H": 1, "C": 4, "N": 3, "O": 2, "F": 1, "He": 0, "Ne": 0}
PLACE = {"H": (1, 1), "He": (18, 1), "Li": (1, 2), "Be": (2, 2), "B": (13, 2), "C": (14, 2), "N": (15, 2), "O": (16, 2), "F": (17, 2), "Ne": (18, 2)}
assert all(BONDS[s] == 8 - OUTER[s] for s in "CNOF")
W, H = 1.5, 1.6


@figure("s14-04-how-many-bonds", size=(FULL, 1.45), kind="periodic-table",
        alt="The first two rows of the periodic table. Under the symbol stands the number of bonds as short lines and as a number: "
            "H 1, C 4, N 3, O 2, F 1. Helium and neon have 0. Lithium, beryllium and boron have no number.")
def bonds(c):
    page(c, FULL, 1.45)
    for s, (g, row) in PLACE.items():
        col = g - 1 if g < 3 else g - 11
        x, y = 0.72 + col * (W + 0.05), 1.86 - (row - 1) * (H + 0.08)
        n = BONDS.get(s)
        c.rounded_rect(x, y, x + W, y + H, 0.07, color=MARK if n else "muted", width=1.1 if n else 0.7, fill=tint(MARK, 0.88) if n else "white")
        symbol(c, (x + W / 2, y + 1.17), s, colour="ink" if n is not None else "muted")
        if n is None:
            continue
        words(c, (x + W / 2, y + 0.68), str(n), colour=MARK if n else "ink")
        for k in range(n):
            u = x + W / 2 + 0.2 * (k - (n - 1) / 2)
            c.segment((u, y + 0.15), (u, y + 0.4), color=MARK, width=1.5)
