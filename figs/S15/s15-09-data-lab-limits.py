"""S15, Chapter 9, fig:mlr-data-lab-limits. Eight numbers from the list for drinking water, with an empty column."""

from _s15 import page, table
from _s15_09 import WALL

from chb.figlib import FULL, figure

LINES = [("nitrate, as N", "10", "N", 714), ("fluoride", "4.0", "F", 211), ("barium", "2", "Ba", 14.6), ("copper *", "1.3", "Cu", 20.5), ("lead *", "0.015", "Pb", 0.0724),
         ("arsenic", "0.010", "As", 0.1335), ("cadmium", "0.005", "Cd", 0.0445), ("mercury", "0.002", "Hg", 0.00997)]
for _, _v, _s, _n in LINES:                       # the numbers that the text gives at the end
    assert abs(1000 * float(_v) / WALL[_s] / _n - 1) < 0.003, _s


def mass(s):
    return f"{WALL[s]:.1f}" if WALL[s] > 100 else f"{WALL[s]:.2f}"


@figure("s15-09-data-lab-limits", size=(FULL, 3.0), kind="drawing",
        alt="A table with eight lines: milligrams in each litre and the molar mass. " + " ".join(f"{n.strip(' *')} {v} and {mass(s)}." for n, v, s, _ in LINES)
            + " A star marks the action levels of copper and lead. The last column, micromoles in each litre, is empty.")
def f(c):
    page(c, FULL, 3.0)
    rows = [(n, v, mass(s), None) for n, v, s, _ in LINES]
    low = table(c, 0.35, 7.4, [3.4, 2.7, 3.3, 3.2], rows, heads=["what", "mg/L", "molar mass, g/mol", r"$\text{µmol/L}$"], high=0.76, head=0.62)
    c.text((0.4, low - 0.35), "* action level", pos="right", gap=0, color="mutedtext")
