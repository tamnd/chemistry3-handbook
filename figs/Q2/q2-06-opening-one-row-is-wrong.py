"""Q2, Chapter 6, fig:ens-opening. Six entropies from the sums of this chapter beside the values of the tables. The odd row is not marked."""

from _q2_06 import FULL, GREY, HYBRID, SMALL, figure, page, table, words
from _q2_06_gases import SIX, climb

H = 2.35
NAMES = (r"water, H$_2$O", r"methane, CH$_4$", r"nitrogen, N$_2$", "carbon monoxide, CO", r"carbon dioxide, CO$_2$", r"ethane, C$_2$H$_6$")
S = [climb(s) for s in SIX]
ROWS = [(n, str(w), f"{s['S']:.2f}", f"{s['book'] + 1e-6:.2f}") for n, w, s in zip(NAMES, (3, 9, 1, 1, 4, 18), S, strict=True)]
assert [r[2] for r in ROWS] == ["188.72", "186.32", "191.60", "197.65", "213.79", "228.41"], ROWS
assert [r[3] for r in ROWS] == ["188.84", "186.37", "191.61", "197.66", "213.79", "229.16"], ROWS


@figure("q2-06-opening-one-row-is-wrong", size=(FULL, H), kind="drawing",
        alt="A table with six gases, the number of their waves, the entropy from our sums and the entropy of the tables, in joules per kelvin and mole. Water: 3 waves, 188.72 and 188.84. Methane: 9 waves, 186.32 and 186.37. "
            "Nitrogen: 1 wave, 191.60 and 191.61. Carbon monoxide: 1 wave, 197.65 and 197.66. Carbon dioxide: 4 waves, 213.79 and 213.79. Ethane: 18 waves, 228.41 and 229.16.")
def f(c):
    page(c, H)
    table(c, 0.3, 5.75, (5.0, 2.2, 2.9, 2.9), ("gas", "waves", "from sums", "in the table"), ROWS, height=0.64, colours={(i, 2): HYBRID for i in range(6)})
    words(c, 6.73, 0.35, "entropy in J/(mol K) at 298.15 K and 1 bar", size=SMALL, color=GREY)
