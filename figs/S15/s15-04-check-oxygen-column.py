"""S15, Chapter 4, fig:kar-check-oxygen-column. Six rows with the share of oxygen, and two empty columns."""

from _s15 import page, table
from _s15_04 import SHARE, num

from chb.figlib import FULL, figure

ROWS = ("oxygen", "water", "carbon monoxide", "carbon dioxide", "acetic acid", "acetic anhydride")
assert min(SHARE[g]["O"] for g in ROWS) == 16 and all(SHARE[g]["O"] % 16 == 0 for g in ROWS)


@figure("s15-04-check-oxygen-column", size=(0.95 * FULL, 2.05), kind="drawing",
        alt="A table with six rows and the share of oxygen: oxygen 32, water 16, carbon monoxide 16, carbon dioxide 32, acetic acid 32, acetic anhydride 48. Two columns are empty: divided by the smallest share, and atoms of oxygen.")
def oxygen(c):
    page(c, 0.95 * FULL, 2.05)
    rows = [[g, num(SHARE[g]["molecule"]), num(SHARE[g]["O"]), None, None] for g in ROWS]
    table(c, 0.2, 5.05, [3.4, 1.9, 1.7, 2.9, 2.5], rows, heads=["gas or vapour", "molecule", "oxygen", "÷ smallest share", "atoms of O"], high=0.68, head=0.66)
