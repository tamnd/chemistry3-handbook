"""E1, Chapter 9, fig:scl-problem-ph. Problem: a table of pH values with three mistakes in it."""

from _e1 import page

from chb.figlib import WIDE, figure
from chb.figlib.table import Table

ROWS = [["vinegar", "2.4", "0.040", "acid"], ["lemon juice", "2.3", "0.0050", "acid"], ["tap water", "7.2", r"$6.3\times10^{-8}$", "neutral"],
        ["baking soda in water", "8.4", r"$4.0\times10^{-9}$", "acid"], ["bath soap", "9.5", r"$3.2\times10^{-10}$", "base"], ["washing soda in water", "11.7", r"$2.0\times10^{12}$", "base"]]
RIGHT = (0.0040, 0.0050, 6.3e-8, 4.0e-9, 3.2e-10, 2.0e-12)
for row, true in zip(ROWS, RIGHT):
    assert abs(10 ** -float(row[1]) / true - 1) < 0.02
shown = [float(r[2].replace("\\times10^{", "e").strip("$}")) for r in ROWS]
assert [k for k, (a, b) in enumerate(zip(shown, RIGHT)) if a != b] == [0, 5]          # the third mistake is the word for baking soda


@figure("e1-09-problem-ph-table", size=(WIDE, 1.8), kind="graph",
        alt="A table with mistakes. Vinegar, pH 2.4, 0.040 mol/L, acid. Lemon juice, 2.3, 0.0050, acid. Tap water, 7.2, 6.3 times ten to the "
            "minus eight, neutral. Baking soda in water, 8.4, 4.0 times ten to the minus nine, acid. Bath soap, 9.5, 3.2 times ten to "
            "the minus ten, base. Washing soda in water, 11.7, 2.0 times ten to the twelve, base.")
def wrong(c):
    page(c, WIDE, 1.8)
    Table(c, ROWS, head=["in the house", "pH", "hydrogen ions, mol/L", "kind"], widths=(3.9, 1.3, 3.7, 1.7), height=0.6, at=(0.03, 4.35), align="left", pad=0.12)
