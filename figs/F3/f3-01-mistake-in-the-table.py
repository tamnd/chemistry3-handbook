"""F3, Chapter 1, fig:val-mistake-in-the-table. The 96 results of the class, each one a dot."""

from collections import Counter

from _f3_01 import CLASS, MEAN, READ

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ALL = sorted(round(1e4 * v) for row in CLASS.values() for v in row)          # in units of 0.0001 mm
assert len(ALL) == 96 and ALL[0] == 466 and ALL[1] == 655 and ALL[-1] == 864 and round(1e4 * CLASS["U"][3]) == 466
assert [round(1e4 * v) for v in CLASS["U"][:3]] == [759, 766, 772]


@figure("f3-01-mistake-in-the-table", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="A pile of dots over a line of thicknesses. It has 95 dots between 0.065 and 0.087 millimetres, with its top near 0.077. One "
            "dot lies by itself far to the left, at 0.0466 millimetres.")
def mistake_in_the_table(c):
    pile = Counter(v // 5 for v in ALL)
    top = max(pile.values())
    f = ph.Frame(c, (450, 880), (0, top + 1.5))
    ticks = (450, 500, 550, 600, 650, 700, 750, 800, 850)
    c.segment(f(445, 0), f(885, 0), width=0.8)
    for t in ticks:
        c.segment(f(t, 0), f(t, -0.35), width=0.7)
        c.text(f(t, -1.15), f"{t / 1e4:.3f}", pos="center", size="footnotesize")
    seen = Counter()
    for v in ALL:
        k = v // 5
        seen[k] += 1
        c.point(f(5 * k + 2.5, seen[k] - 0.4), color=MEAN if v == 466 else READ, r=1.9)
    c.text(f(467, 1.7), "0.0466", pos="center", color=MEAN)
    c.text(f(475, 0.7), "the fourth result of student U", pos="right", gap=0, color=MEAN)
    c.text(f(665, -2.9), "Thickness of one sheet (mm)", pos="center")
