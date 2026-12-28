"""M2, Chapter 7, fig:rtb-ring-or-chain. Twenty atoms as a ring and as an open chain: the same limits, and other places in between."""

from _m2_bands import (
    ATOM,
    BACK,
    FULL,
    MARK,
    chain,
    figure,
    ladder,
    limits,
    math,
    page,
    ring,
    say,
)

assert round(chain(20)[0], 3) == -1.978 and round(ring(20)[0], 3) == -2


@figure("m2-07-ring-or-open-chain", size=(FULL, 2.7), kind="energy-profile",
        alt="Two columns of levels between the same dashed limits. Left, a ring of twenty atoms: one level on the lower limit, nine pairs, one level on the upper limit. "
            "Right, an open chain of twenty atoms: twenty single levels that begin a little above the lower limit and end a little below the upper one.")
def both(c):
    page(c, FULL, 2.7)
    y0, s, n = 3.45, 1.4, 20
    limits(c, 1.95, 13.2, y0, s)
    ladder(c, 5.0, y0, s, ring(n), electrons=n, w=0.55, width=1.6)
    ladder(c, 10.6, y0, s, chain(n), electrons=n, w=1.24, width=1.6)
    r = 0.6
    for k in range(n):
        a = 2 * math.pi * k / n
        c.circle((3.0 + r * math.cos(a), y0 + 0.75 + r * math.sin(a)), 0.055, color=None, fill=ATOM, layer=MARK)
        c.circle((7.1 + 0.12 * k, y0 + 0.75), 0.055, color=None, fill=ATOM, layer=MARK)
    c.circle((3.0, y0 + 0.75), r, color="muted", width=0.7, layer=BACK)
    c.segment((7.1, y0 + 0.75), (7.1 + 0.12 * 19, y0 + 0.75), color="muted", width=0.7, layer=BACK)
    say(c, 5.0, 0.1 + 0.2, "a ring of twenty")
    say(c, 10.6, 0.3, "an open chain of twenty")
