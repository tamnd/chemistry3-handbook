"""F3, Chapter 3, fig:sca-problem-which-crowd. Three made-up crowds of 20 readings on one scale."""

from statistics import NormalDist

from _f3_03 import READ, deviation, mean

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def crowd(m, s):
    """Twenty readings at even steps of the bell, with the mean m and the standard deviation s."""
    v = [NormalDist().inv_cdf((i + 0.5) / 20) for i in range(20)]
    k = deviation(v)
    return [m + s * x / k for x in v]


CROWDS = [crowd(5.0, 0.1), crowd(5.0, 0.1 * 20 ** 0.5), crowd(5.25, 0.1)]
assert [round(deviation(v), 2) for v in CROWDS] == [0.1, 0.45, 0.1]
assert [round(mean(v), 2) for v in CROWDS] == [5.0, 5.0, 5.25]
assert 4.05 < min(CROWDS[1]) < 4.15 and 5.85 < max(CROWDS[1]) < 5.95


@figure("f3-03-problem-which-crowd", size=(WIDE, 2.3), aspect="auto", kind="graph",
        alt="Three rows of 20 dots over one scale from 4.0 to 6.0 mL. In row a the dots lie close together round 5.0. In "
            "row b they spread from 4.1 to 5.9 round 5.0. In row c they lie as close as in row a, but round 5.25.")
def which_crowd(c):
    f = ph.Frame(c, (3.9, 6.1), (0, 9.6))
    ticks = [4.0, 4.5, 5.0, 5.5, 6.0]
    f.axes("", "", xticks=ticks, xticklabels=[f"{t:.1f}" for t in ticks], yticks=[], grid=False, over=(0.03, 0.0),
           yat=None)
    c.path([f(5, 0), f(5, 9.6)], color="muted", width=0.7, dash="dashed")
    for values, y, name in zip(CROWDS, (6.8, 3.6, 0.4), "abc", strict=True):
        piled = {}
        for v in values:
            k = round((v - 5) / 0.035)
            n = piled[k] = piled.get(k, 0) + 1
            c.point(f(5 + 0.035 * k, y + 0.5 * (n - 1)), color=READ, r=1.8)
        c.text(f(3.9, y + 0.5), f"({name})", pos="right", gap=0)
    c.text(f(6.1, -1.9), "volume in mL", pos="left", gap=0)
