"""S15, Chapter 8, fig:yld-problem-chain. Two plans, one with three steps and one with six. The bars after the start are left out."""

from _s15 import STRUT, page
from _s15_08 import MADE, rect

from chb.figlib import FULL, figure


@figure("s15-08-problem-chain", size=(FULL, 1.75), kind="graph",
        alt="Two plans. Plan A: a bar of 100 at the start and three empty places, each step keeps 80 percent. Plan B: a bar of 100 at the start and six empty places, each step keeps 90 percent.")
def f(c):
    page(c, FULL, 1.75)
    for x0, n, name in ((0.3, 3, r"Plan A: each step keeps 80 \%"), (5.75, 6, r"Plan B: each step keeps 90 \%")):
        c.text((x0 + 0.1, 4.1), STRUT + name, pos="right")
        for k in range(n + 1):
            x = x0 + 0.55 + 1.08 * k
            rect(c, x - 0.4, 0.85, x + 0.4, 0.85 + 2.8, None if k else MADE, dash="dashed" if k else "solid", edge="muted" if k else "ink")
            c.text((x, 2.25), STRUT + ("?" if k else "100"), size="large", color="mutedtext" if k else "ink")
            c.text((x, 0.45), STRUT + ("start" if k == 0 else str(k)))
        c.segment((x0, 0.85), (x0 + 1.08 * n + 1.1, 0.85), width=1.0)
