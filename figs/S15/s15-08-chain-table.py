"""S15, Chapter 8, fig:yld-chain-table. What is left after one to five equal steps."""

from _s15 import STRUT, page, table
from _s15_08 import MADE, short, steps

from chb.figlib import FULL, figure, tint

COLS = (50, 80, 90, 95)
LEFT = {q: steps(q, 5) for q in COLS}
assert [short(v) for v in LEFT[95][1:]] == ["95", "90.2", "85.7", "81.5", "77.4"] and [short(v) for v in LEFT[80][1:]] == ["80", "64", "51.2", "41.0", "32.8"]


def cell(v):
    """A bar and its number beside it, as long as the number is large."""
    def draw(c, x, y):
        c.path([(x - 1.1, y - 0.2), (x - 1.1 + 1.45 * v / 100, y - 0.2), (x - 1.1 + 1.45 * v / 100, y + 0.2), (x - 1.1, y + 0.2)], closed=True, color=None, fill=tint(MADE, 0.72))
        c.text((x + 0.8, y), STRUT + ("6.25" if abs(v - 6.25) < 1e-9 else short(v)))
    return draw


@figure("s15-08-chain-table", size=(FULL, 1.75), kind="graph",
        alt="A table with a bar beside each number. The columns are steps of 50, 80, 90 and 95 percent, the rows are one to five steps. 50 percent: 50, 25, 12.5, 6.25, 3.1. 80 percent: 80, 64, 51.2, 41.0, 32.8. 90 percent: 90, 81, 72.9, 65.6, 59.0. 95 percent: 95, 90.2, 85.7, 81.5, 77.4.")
def f(c):
    page(c, FULL, 1.75)
    table(c, 0.25, 4.3, (2.9, 2.525, 2.525, 2.525, 2.525), [[f"{k} step" + "s" * (k > 1), *[cell(LEFT[q][k]) for q in COLS]] for k in range(1, 6)],
          heads=("each step keeps", *[rf"{q} \%" for q in COLS]), high=0.68, head=0.7)
