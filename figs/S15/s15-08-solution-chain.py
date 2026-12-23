"""S15, Chapter 8, fig:yld-solution-chain. Both plans with all their bars."""

from _s15 import STRUT, page
from _s15_08 import MADE, rect, short, steps

from chb.figlib import FULL, figure

A, B = steps(80, 3), steps(90, 6)
assert [short(v) for v in A] == ["100", "80", "64", "51.2"] and [short(v) for v in B] == ["100", "90", "81", "72.9", "65.6", "59.0", "53.1"]


@figure("s15-08-solution-chain", size=(FULL, 1.75), kind="graph",
        alt="Two plans with bars. Plan A, three steps of 80 percent: 100, 80, 64, 51.2. Plan B, six steps of 90 percent: 100, 90, 81, 72.9, 65.6, 59.0, 53.1.")
def f(c):
    page(c, FULL, 1.75)
    for x0, left, name in ((0.3, A, r"Plan A: each step keeps 80 \%"), (5.75, B, r"Plan B: each step keeps 90 \%")):
        c.text((x0 + 0.1, 4.1), STRUT + name, pos="right")
        for k, v in enumerate(left):
            x = x0 + 0.55 + 1.08 * k
            rect(c, x - 0.4, 0.85, x + 0.4, 0.85 + 2.8, None, dash="dashed", edge="muted")
            rect(c, x - 0.4, 0.85, x + 0.4, 0.85 + 0.028 * v, MADE)
            c.text((x, 0.85 + 0.014 * v), STRUT + short(v))
            c.text((x, 0.45), STRUT + ("start" if k == 0 else str(k)))
        c.segment((x0, 0.85), (x0 + 1.08 * len(left), 0.85), width=1.0)
