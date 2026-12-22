"""F3, Chapter 10, fig:odd-best-two-of-three. Twenty simulated sets of three, with both answers for each. The moving form has the
same sets (interactive/best-two-of-three)."""

import json
import math
import os
import random
import re

from _f3_10 import FAR, READ, ROOT, mean

from chb.figlib import FULL, figure

_draw = random.Random(25)
SETS = [sorted(round(_draw.gauss(0, 1), 1) for _ in range(3)) for _ in range(20)]


def split(s):
    """The mean of the closest two, and the reading that is left."""
    a, b, d = s
    return ((a + b) / 2, d) if b - a < d - b else ((b + d) / 2, a)


# For a million sets the scatter is 0.798 for the pair and 0.577 for all three. Twenty sets come near to that, not closer.
PAIR = math.sqrt(mean([split(s)[0] ** 2 for s in SETS]))
ALL = math.sqrt(mean([mean(s) ** 2 for s in SETS]))
assert abs(PAIR - 0.798) < 0.1 and abs(ALL - 0.577) < 0.1 and round(PAIR, 2) == 0.85 and round(ALL, 2) == 0.62
assert all(abs((s[1] - s[0]) - (s[2] - s[1])) > 0.05 for s in SETS)          # no set with two equal gaps
with open(os.path.join(ROOT, "interactive", "best-two-of-three", "figure.js"), encoding="utf-8") as _fh:
    _js = _fh.read()
assert json.loads(re.search(r"SETS = (\[\[.*?\]\])", _js, re.DOTALL).group(1)) == SETS          # the moving form has the same sets
SIDE = sum((split(s)[1] - split(s)[0]) * -split(s)[0] > 0 for s in SETS)
assert SIDE == 15


@figure("f3-10-best-two-of-three", size=(FULL, 3.6), kind="graph", aspect="auto",
        alt="Twenty rows, each with three readings around a line in the middle, the truth. One reading of each row is an open ring, the odd one. A "
            "bar marks the mean of the closest two and a triangle the mean of all three. In 14 of the 20 rows the triangle lies closer "
            "to the middle than the bar, and in 15 the ring lies on the side of the truth.")
def best_two(c):
    assert sum(abs(split(s)[0]) > abs(mean(s)) for s in SETS) == 14

    def x(v):
        return 2.3 * v
    top = 0.38 * 20
    c.segment((x(0), 0), (x(0), top + 0.1), color="muted", width=0.9)
    c.text((x(0), top + 0.35), "truth", pos="center", color="muted", gap=0)
    for k, s in enumerate(SETS):
        y = top - 0.38 * (k + 0.5)
        c.segment((x(-2.6), y), (x(2.6), y), color="#D8D8D8", width=0.4)
        p, odd = split(s)
        left = list(s)
        left.remove(odd)
        shift = 0.05 if left[0] == left[1] else 0
        for i, v in enumerate(left):
            c.point((x(v) + (2 * i - 1) * shift, y), color=READ, r=2.0)
        c.point((x(odd), y), color=READ, hollow=True, r=2.4)
        c.segment((x(p), y - 0.16), (x(p), y + 0.16), color=FAR, width=1.7)
        m = mean(s)
        c.polygon([(x(m), y + 0.02), (x(m) - 0.09, y - 0.15), (x(m) + 0.09, y - 0.15)], fill="ink", color="ink", width=0.3)
    c.segment((x(-2.6), -0.1), (x(2.6), -0.1), width=0.6)
    for t in range(-2, 3):
        c.tick((x(t), -0.1))
        c.label((x(t), -0.1), str(t), pos="below", size="footnotesize", tick=True)
    c.text((x(0), -0.95), "distance from the truth, in units of the scatter of one reading", pos="center", gap=0)
