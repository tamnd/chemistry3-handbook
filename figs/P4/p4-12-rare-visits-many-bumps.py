"""P4, Chapter 12, fig:cro-visits. The touches of A with a partner along the time, in a gas and in a liquid. Simulated."""

from _p4_12 import B_COL, FULL, HIDDEN, lines, np, page

from chb.figlib import figure

X0, X1 = 2.3, 13.0


def strokes(seed=8):
    """Two rows of touches between 0 and 1. In the gas each visit is one touch, in the liquid it is a group."""
    rng = np.random.default_rng(seed)
    gas = np.cumsum(0.025 + rng.exponential(0.035, 40))
    visits = np.cumsum(0.14 + rng.exponential(0.09, 8)) - 0.09
    many = [v + np.cumsum(0.0045 + rng.exponential(0.0035, int(n))) for v, n in zip(visits, 1 + rng.geometric(1 / 9, 8), strict=True)]
    return gas[gas < 0.98], [m for m in many if m[-1] < 0.98]


@figure("p4-12-rare-visits-many-bumps", size=(FULL, 1.75), kind="drawing",
        alt="Two rows of short strokes along the time. In the upper row, a gas, single strokes stand far apart. In the lower row, a liquid, there are "
            "long empty stretches, and then groups with many strokes close together. One group has a bracket with the words one visit.")
def visits(c):
    page(c, FULL, 1.75)
    gas, many = strokes()
    at = lambda t: X0 + (X1 - X0) * t  # noqa: E731
    for y, first in ((3.25, "in a gas"), (1.45, "in a liquid")):
        c.text((0.2, y + 0.35), first, pos="right", gap=0)
        c.path([(X0 - 0.1, y), (X1 + 0.2, y)], color="muted", width=0.8, arrow="->")
    for t in gas:
        c.segment((at(t), 3.25), (at(t), 3.95), color=B_COL, width=1.3)
    for m in many:
        for t in m:
            c.segment((at(t), 1.45), (at(t), 2.15), color=B_COL, width=1.0)
    big = max(many, key=len)
    c.brace((at(big[-1]) + 0.08, 1.3), (at(big[0]) - 0.08, 1.3), "")
    lines(c, at((big[0] + big[-1]) / 2), 0.75, "one visit", color=HIDDEN)
    c.text((X1 + 0.2, 0.75), "time", pos="left", gap=0, color="muted")
    assert 3 <= len(many) <= 6 and len(big) >= 9 and len(gas) >= 12
