"""F3, Chapter 8, fig:two-how-many-readings. Readings in each group that show a gap in 80 of 100 experiments."""

import math

from _f3_08 import GAP, OTHER, limit_of_t

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def below(z):
    return 0.5 * math.erfc(-z / math.sqrt(2))


def found(n, gap):
    """The share of experiments with P below 0.05: two groups of n readings, and a true gap in units of the scatter."""
    nu, shift = 2 * n - 2, gap * math.sqrt(n / 2)
    limit = limit_of_t(0.05, nu)
    front = math.log(2) + nu / 2 * math.log(nu / 2) - math.lgamma(nu / 2)
    total, step = 0.0, 0.002
    for k in range(1, 1500):                      # r is the found scatter divided by the true one
        r = k * step
        total += math.exp(front + (nu - 1) * math.log(r) - nu * r * r / 2) * step * (below(shift - limit * r) + below(-shift - limit * r))
    return total


def needed(gap):
    n = max(2, int(2 * 2.8 ** 2 / gap ** 2) - 1)
    while found(n, gap) < 0.80:
        n += 1
    return n


N = {g: needed(g) for g in (2, 1.5, 1, 0.75, 0.5, 0.25)}
assert list(N.values()) == [6, 9, 17, 29, 64, 253]
assert [f"{100 * found(n, 1):.0f}" for n in (2, 3, 5)] == ["10", "16", "29"]


@figure("f3-08-how-many-readings", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="A falling straight row of six dots. At a gap of a quarter of s it takes 253 readings in each group, at half of s 64, "
            "at three quarters 29, at one s 17, at one and a half 9 and at two s 6.")
def how_many_readings(c):
    lg = math.log2
    f = ph.Frame(c, (-2.75, 1.5), (1.2, 8.9))
    c.path([f(-2.3, 8.7), f(-2.3, 2), f(1.25, 2)], width=0.8)
    for g, words in ((0.25, "0.25"), (0.5, "0.5"), (1, "1"), (2, "2")):
        c.tick(f(lg(g), 2))
        c.text(f(lg(g), 2), words, pos="below", gap=3)
    for n in (4, 8, 16, 32, 64, 128, 256):
        c.path([f(-2.33, lg(n)), f(-2.3, lg(n))], width=0.7)
        c.text(f(-2.33, lg(n)), str(n), pos="left", gap=3)
    c.path([f(lg(0.235), lg(2 * 2.8 ** 2 / 0.235 ** 2)), f(lg(1.95), lg(2 * 2.8 ** 2 / 1.95 ** 2))], color=GAP, width=0.9, dash="dashed")
    for g, n in N.items():
        c.point(f(lg(g), lg(n)), color=OTHER, r=2.6)
        c.text(f(lg(g) + 0.07, lg(n) + 0.28), str(n), pos="right", gap=0, color=OTHER)
    c.text(f(-2.25, 8.75), "readings in each group", pos="right", gap=0)
    c.text(f(-0.5, 0.75), "gap divided by $s$", pos="center")
    c.text(f(-1.75, 4.6), r"the rule $16\,(s/\mathrm{gap})^2$", pos="center", color=GAP)
