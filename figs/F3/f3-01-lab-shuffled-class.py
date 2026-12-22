"""F3, Chapter 1, fig:val-lab-shuffled-class. The means of the 24 students, and the means after three simulated shuffles of the 95 results."""

import random

from _f3_01 import CLASS, MEAN, READ

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

GOOD = [[v for v in row if v != 0.0466] for row in CLASS.values()]
ALL = [v for row in GOOD for v in row]
_g = random.Random(1977)


def groups(values):
    """The means of 23 groups of four and one of three."""
    return [sum(values[k:k + 4]) / len(values[k:k + 4]) for k in range(0, 95, 4)]


ROWS = [("the class", [sum(v) / len(v) for v in GOOD])]
WIDTHS = []
for _k in range(10):
    _g.shuffle(ALL)
    WIDTHS.append(round(max(groups(ALL)) - min(groups(ALL)), 4))
    if _k < 3:
        ROWS.append((f"shuffle {_k + 1}", groups(ALL)))
assert len(GOOD) == 24 and len(ALL) == 95 and all(len(m) == 24 for _, m in ROWS)
assert f"{max(ROWS[0][1]) - min(ROWS[0][1]):.4f}" == "0.0117"
assert WIDTHS == [0.0056, 0.0073, 0.0086, 0.0117, 0.0074, 0.0049, 0.0070, 0.0068, 0.0083, 0.0075]     # the ten in the text


@figure("f3-01-lab-shuffled-class", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="Four rows of 24 short strokes on one axis from 0.069 to 0.083 millimetres. The strokes of the class spread from 0.070 to 0.082. "
            "The strokes of the three shuffles stand closer together around 0.077.")
def lab_shuffled_class(c):
    f = ph.Frame(c, (0.0655, 0.083), (0.4, 4.7))
    c.segment(f(0.069, 0.4), f(0.083, 0.4), width=0.9)
    for t in (0.070, 0.072, 0.074, 0.076, 0.078, 0.080, 0.082):
        c.segment(f(t, 0.4), f(t, 0.3), width=0.8)
        c.text(f(t, 0.02), f"{t:.3f}", pos="center", size="footnotesize")
    for i, (name, means) in enumerate(ROWS):
        y, colour = 4.2 - 1.0 * i, READ if i else MEAN
        c.segment(f(min(means), y), f(max(means), y), color=colour, width=0.7)
        for v in means:
            c.segment(f(v, y - 0.2), f(v, y + 0.2), color=colour, width=1.5)
        c.text(f(0.0657, y), name, pos="right", gap=0, color=colour)
    c.text(f(0.076, -0.5), "Mean of a student or of a group (mm)", pos="center")
