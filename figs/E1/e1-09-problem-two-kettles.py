"""E1, Chapter 9, fig:scl-problem-kettles. Problem: the mass of two kettles over ten weeks. The readings are invented."""

from _e1_09 import RUST, WATER_BAR

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

A = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 9)          # g gained, town A
B = (0, 0, 1, 1, 1, 2, 6, 2, 3, 3, 3)          # g gained, town B; week 6 is the reading that the problem asks about
LITRES, SHARE = 7 * 1.5, 0.30
true = {"A": 300, "B": 110}                    # mg/L, the waters from which the readings were made
for town, got in (("A", A), ("B", B)):
    line = [true[town] * LITRES * SHARE * k / 1000 for k in range(11)]
    assert all(abs(round(m) - g) <= 1 for k, (m, g) in enumerate(zip(line, got)) if (town, k) != ("B", 6))
assert [round(1000 * g / 10 / LITRES / SHARE) for g in (9, 3)] == [286, 95]
assert [round(1000 * g / 10 / LITRES / SHARE) for g in (8, 10, 2, 4)] == [254, 317, 63, 127]


@figure("e1-09-problem-two-kettles", size=(WIDE, 2.4), kind="graph", aspect="auto",
        alt="A graph of the gain in mass of two kettles over ten weeks. The points of town A rise evenly to 9 grams. Those of town B rise to 3 grams, and one of "
            "them, in week 6, stands at 6 grams.")
def kettles(c):
    pl.plot_frame(c, 0, 10, 0, 10, x="\\text{weeks}", y="\\text{gain}", yunit="g", xticks=range(0, 11, 2), yticks=range(0, 11, 2))
    for k in range(11):
        c.point((k, A[k]), color=RUST, r=2.8)
        c.point((k, B[k]), color=WATER_BAR, r=2.8, hollow=True)
    c.text((6.2, 8.3), "town A", pos="left", color=RUST)
    c.text((8.6, 1.6), "town B", color=WATER_BAR)
