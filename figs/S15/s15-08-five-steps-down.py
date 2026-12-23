"""S15, Chapter 8, fig:yld-five-steps-down. Five steps that keep 90 percent each. The moving twin is interactive/five-steps-down."""

from _s15 import STRUT, page
from _s15_08 import short, standing, steps

from chb.figlib import FULL, figure

LEFT = steps(90, 5)
assert [short(v) for v in LEFT] == ["100", "90", "81", "72.9", "65.6", "59.0"]
K = 0.036                                         # cm on the page for one percent


@figure("s15-08-five-steps-down", size=(FULL, 2.1), kind="graph",
        alt="Six bars. The start has 100. After each step 90 percent of the bar before is left: 90, 81, 72.9, 65.6 and 59.0. A dashed part at the top of each bar is what this step has lost: 10, 9, 8.1, 7.3 and 6.6.")
def f(c):
    page(c, FULL, 2.1)
    for k, v in enumerate(LEFT):
        x, before = 1.35 + 2.15 * k, LEFT[k - 1] if k else v
        standing(c, x, 0.95, 1.0, v, before, K)
        c.text((x, 0.95 + 0.5 * v * K), STRUT + short(v), size="large")
        c.text((x, 0.55), STRUT + ("start" if k == 0 else f"step {k}"))
        if k:
            c.text((x, 0.95 + before * K + 0.24), STRUT + "lost: " + short(before - v), color="mutedtext")
    c.segment((0.5, 0.95), (13.0, 0.95), width=1.0)
    c.text((12.9, 5.0), "What is left, in percent of the promise.", pos="left", color="mutedtext")
