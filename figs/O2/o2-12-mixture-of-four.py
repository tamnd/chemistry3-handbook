"""O2, Chapter 12, fig:amn-mixture. The shares of nitrogen with 0 to 4 chains for one haloalkane for each ammonia, all steps equally fast."""

import math

from _o2_12 import BUSY, OUT, PAIR, PROTON, bar, page, panel, words

from chb.figlib import FULL, figure

H = 2.75


def shares(each=1.0):
    """The shares with 0, 1, 2, 3 and 4 chains when each nitrogen atom has got `each` chains on average. A full atom takes no fifth."""
    def poisson(t):
        p = [math.exp(-t) * t ** k / math.factorial(k) for k in range(4)]
        return [*p, 1 - sum(p)]

    low, high = 0.0, 60.0
    for _ in range(80):
        t = (low + high) / 2
        low, high = (t, high) if sum(k * s for k, s in enumerate(poisson(t))) < each else (low, t)
    return poisson(t)


@figure("o2-12-mixture-of-four", size=(FULL, H), aspect="auto", kind="graph",
        alt="Five bars for the nitrogen atoms with none, one, two, three and four chains: 36.6, 36.8, 18.5, 6.2 and 1.9 percent. Over each bar is a nitrogen atom with its chains as short zigzag lines. The bar "
            "with one chain is marked as the wanted product.")
def mixture(c):
    page(c, FULL, H)
    y0 = 1.25

    def at(s):
        return y0 + 9.4 * s

    s = shares()
    assert [round(100 * a, 1) for a in s] == [36.6, 36.8, 18.5, 6.2, 1.9]
    c.path([(1.4, y0), (13.2, y0)], color="ink", width=1.0)
    c.path([(1.4, y0), (1.4, 5.6)], color="ink", width=1.0, arrow="->")
    for v in (0, 0.1, 0.2, 0.3, 0.4):
        c.path([(1.3, at(v)), (1.4, at(v))], color="ink", width=1.0)
        words(c, 1.2, at(v), rf"{100 * v:.0f}\,\%", pos="left")
    for k, a in enumerate(s):
        x = 2.75 + 2.3 * k
        colour = ("#475569", PAIR, OUT, BUSY, PROTON)[k]
        bar(c, x, y0, at(a), 1.3, colour, 0.7)
        words(c, x, at(a) + 0.3, rf"{100 * a:.1f}\,\%", colour)
        words(c, x, 0.9, ("none", "one", "two", "three", "four")[k])
        y = at(a) + 1.25
        words(c, x, y, r"$\mathrm{N}$", colour)
        for j in range(k):
            t = {1: (90,), 2: (30, 150), 3: (90, 210, 330), 4: (45, 135, 225, 315)}[k][j]
            u, v = math.cos(math.radians(t)), math.sin(math.radians(t))
            q = [(x + (0.24 + 0.15 * i) * u - (0.06 if i % 2 else -0.06) * v, y + (0.24 + 0.15 * i) * v + (0.06 if i % 2 else -0.06) * u) for i in range(5)]
            c.path(q, color=colour, width=1.2)
    words(c, 7.3, 0.38, "chains at the nitrogen atom")
    panel(c, 7.0, 5.75, 12.6, 6.55, PAIR, 0.94)
    words(c, 9.8, 6.15, "wanted: one chain, 36.8 %".replace("%", r"\%"), PAIR)
    c.path([(6.9, 6.15), (5.6, 6.15)], color=PAIR, width=1.2, arrow="->")
