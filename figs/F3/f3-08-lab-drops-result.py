"""F3, Chapter 8, fig:two-lab-drops-result. Ten pairs of twenty drops, simulated, and their differences."""

import random

from _f3_08 import AIR, GAP, MADE, deviation, gap_of, limit_of_t, mean, of_mean, p_of_t

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def game(seed):
    """Ten pairs in g: a habit of the pair (0.03 g) that both halves share, and an error of each half (0.015 g). The gap is 0.02 g."""
    r, slow, fast = random.Random(seed), [], []
    for _ in range(10):
        habit = r.gauss(0, 0.03)
        r.random()                                     # the coin for the order; the game has no effect of the order
        slow.append(round(1.10 + habit + r.gauss(0, 0.015), 2))
        fast.append(round(1.08 + habit + r.gauss(0, 0.015), 2))
    return slow, fast, [round(a - b, 2) for a, b in zip(slow, fast, strict=True)]


SLOW, FAST, D = game(10)
M, U, T95 = mean(D), of_mean(D), limit_of_t(0.05, 9)
assert SLOW == [1.06, 1.15, 1.07, 1.08, 1.09, 1.13, 1.17, 1.11, 1.08, 1.07]          # the table of the lab page
assert FAST == [1.06, 1.13, 1.10, 1.03, 1.04, 1.11, 1.16, 1.08, 1.02, 1.06]
assert D == [0.0, 0.02, -0.03, 0.05, 0.05, 0.02, 0.01, 0.03, 0.06, 0.01]
assert f"{M:.3f} {deviation(D):.3f} {U:.4f} {M / U:.1f} {p_of_t(M / U, 9):.2f}" == "0.022 0.027 0.0085 2.6 0.03"
assert f"{M - T95 * U:.3f} {M + T95 * U:.3f} {2.8 * U:.3f}" == "0.003 0.041 0.024" and f"{gap_of(FAST, SLOW)[2]:.1f}" == "1.2"
_seen = sum(abs(mean(d) / of_mean(d)) > T95 for d in (game(s)[2] for s in range(1000, 3000))) / 2000
assert 0.70 < _seen < 0.80                             # about three of four games find the gap


@figure("f3-08-lab-drops-result", size=(FULL, 2.1), panels=2, cols=2, aspect="auto", kind="graph",
        alt="Left: ten lines, each from the mass of twenty slow drops to that of twenty fast drops, between 1.02 and 1.17 grams. "
            "Most lines go down. Right: the ten differences from minus 0.03 to 0.06 grams, with their mean at 0.022 and a range "
            "that ends just above zero.")
def lab_drops_result(cs):
    f = ph.Frame(cs[0], (-0.9, 2.0), (0.97, 1.2))
    cs[0].path([f(-0.35, 1.0), f(-0.35, 1.18)], width=0.8)
    for v in (1.0, 1.05, 1.1, 1.15):
        cs[0].path([f(-0.4, v), f(-0.35, v)], width=0.7)
        cs[0].text(f(-0.4, v), f"{v:.2f}", pos="left", gap=3)
    cs[0].text(f(-0.3, 1.19), "20 drops, g", pos="right", gap=0)
    for a, b in zip(SLOW, FAST, strict=True):
        cs[0].segment(f(0, a), f(1.4, b), color="muted", width=0.7)
        cs[0].point(f(0, a), color=MADE, r=2.0)
        cs[0].point(f(1.4, b), color=AIR, r=2.0)
    cs[0].text(f(0, 0.985), "slow", pos="center", color=MADE)
    cs[0].text(f(1.4, 0.985), "fast", pos="center", color=AIR)
    c, seen = cs[1], {}
    f = ph.Frame(c, (-0.05, 0.075), (-1.6, 5.4))
    c.path([f(-0.045, 0), f(0.07, 0)], width=0.8)
    c.path([f(0, 0), f(0, 3.9)], width=0.6, color="muted", dash="dashed")
    for v in (-0.04, -0.02, 0, 0.02, 0.04, 0.06):
        c.tick(f(v, 0))
        c.text(f(v, 0), (f"{v:.2f}" if v else "0").replace("-", "\u2212"), pos="below", gap=3)
    c.text(f(0.012, -1.45), "slow minus fast, g", pos="center")
    for v in D:
        seen[v] = seen.get(v, 0) + 1
        c.point(f(v, 0.1 + 0.62 * seen[v]), color=GAP, r=2.2)
    low, high = M - T95 * U, M + T95 * U
    c.segment(f(low, 3.4), f(high, 3.4), color=GAP, width=1.6)
    for v in (low, high):
        c.segment(f(v, 3.1), f(v, 3.7), color=GAP, width=1.0)
    c.point(f(M, 3.4), color=GAP, r=2.4)
    c.text(f(M, 4.0), "mean with 95 percent", pos="above", gap=0, color=GAP)
