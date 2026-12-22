"""F1, Chapter 3, fig:bal-rank-count. Substances minus rank, for five lists of substances."""

from _f1_03 import BLUE, GREEN, rank, table

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

CASES = (
    ("ethanol, no water", ("C2H6O", "O2", "CO2"), ("C", "H", "O"), 0),
    ("propane flame", ("C3H8", "O2", "CO2", "H2O"), ("C", "H", "O"), 1),
    ("lime kiln", ("CaCO3", "CaO", "CO2"), ("Ca", "C", "O"), 1),
    ("gas from methane", ("CH4", "H2O", "CO", "CO2", "H2"), ("C", "H", "O"), 2),
    ("violet flask", ("KMnO4", "H2O2", "H2SO4", "K2SO4", "MnSO4", "O2", "H2O"), ("K", "Mn", "S", "H", "O"), 2),
)


@figure("f1-03-rank-count", size=(FULL, 2.3), kind="drawing",
        alt="Five rows of boxes, one box for each substance. Ethanol without water: three substances, all fixed, none free. Propane flame: four, three "
            "fixed, one free. Lime kiln: three, two fixed, one free. Gas from methane: five, three fixed, two free. Violet flask: seven, five fixed, "
            "two free.")
def rank_count(c):
    for i, (name, sp, rows, free) in enumerate(CASES):
        n, r = len(sp), rank(table(sp, rows))
        assert n - r == free, name
        y = 5.6 - 1.25 * i
        c.text((-0.2, y), name, pos="left", gap=0)
        for j, s in enumerate(sp):
            col = BLUE if j < r else GREEN
            c.rounded_rect(1.85 * j + 0.1, y - 0.45, 1.85 * j + 1.8, y + 0.45, 0.12, color=col, fill=tint(col, 0.8), width=1.1)
            c.label((1.85 * j + 0.95, y), ch.tex(s), pos="center", size="footnotesize")
        c.label((14.0, y), rf"{n} - {r} = {free}", pos="center")
    c.text((14.0, 6.7), "free", pos="center", color=GREEN)
    c.view(-4.6, 15.4, 0, 7.1)
