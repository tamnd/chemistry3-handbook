"""F1, Chapter 13, fig:num-too-short. The error of Euler for the pentoxide after ten minutes, when each result is rounded to six decimals."""

import math

from _f1_13 import EXACT, MINUS, PLUS, end, euler

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COUNTS = (10, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6, 2 * 10 ** 6)
WANT = ("0.389416", "0.404917", "0.406408", "0.406549", "0.406700", "0.555555", "1.000000")


def rounded(n):
    """n steps to ten minutes. The loss of a step and the new share are rounded to six decimals, as a table with six decimals would do."""
    y, part = 1.0, 0.9 / n
    for _ in range(n):
        y = round(y - round(part * y, 6), 6)
    return y


ENDS = [rounded(n) for n in COUNTS]
assert tuple(f"{y:.6f}" for y in ENDS) == WANT


@figure("f1-13-too-short", size=(FULL, 2.9), kind="graph",
        alt="The error of the share against the number of steps, both on scales with powers of ten. A straight line falls by ten for each ten times more steps. "
            "The points with six decimals follow it from ten to ten thousand steps, where the error is 0.00002. Then they turn and climb: 0.0001 with a hundred thousand steps, "
            "0.15 with a million and 0.59 with two million.")
def too_short(c):
    f = ph.Frame(c, (0.8, 6.6), (-6.4, 0.2), box=(0, 0, 13.4, 7))
    f.axes(r"\mathrm{number\ of\ steps}", r"\mathrm{error}", "", "", xticks=(1, 2, 3, 4, 5, 6), xticklabels=["10", "100", "1000", "10^4", "10^5", "10^6"],
           yticks=(-6, -4, -2, 0), yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"], over=0.2)
    line = [(math.log10(n), math.log10(EXACT - end(euler, n))) for n in (10, 100, 1000, 10000)]
    slope = line[-1][1] - line[-2][1]
    line += [(5, line[-1][1] + slope), (5.6, line[-1][1] + 1.6 * slope)]
    c.path([f(*p) for p in line], color=MINUS, width=1.3, dash="dashed")
    pts = [f(math.log10(n), math.log10(abs(y - EXACT))) for n, y in zip(COUNTS, ENDS, strict=True)]
    c.path(pts, color=PLUS, width=1.4)
    c.points(pts, color=PLUS, r=3)
    c.text(f(4.35, -5.35), "all digits kept", pos="left", gap=6, color=MINUS)
    c.text(f(6.4, -0.6), "rounded to six decimals", pos="right", gap=6, color=PLUS)
    c.view(-1.6, 19.6, -1.0, 7.8)
