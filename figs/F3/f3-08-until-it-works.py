"""F3, Chapter 8, fig:two-until-it-works. False alarms when one tests after each new reading, simulated."""

import math
import random

from _f3_08 import GAP, MADE, limit_of_t

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

GAMES, START, END = 20000, 5, 50
LIMIT = {n: limit_of_t(0.05, 2 * n - 2) for n in range(START, END + 1)}


def play(rng):
    """The number of readings in each group at the first P below 0.05, or None."""
    sa = sb = qa = qb = 0.0
    for n in range(1, END + 1):
        x, y = rng.gauss(0, 1), rng.gauss(0, 1)
        sa, sb, qa, qb = sa + x, sb + y, qa + x * x, qb + y * y
        if n >= START:
            u = math.sqrt((qa - sa * sa / n + qb - sb * sb / n) / (n - 1) / n)
            if abs(sa - sb) / n > LIMIT[n] * u:
                return n
    return None


_rng = random.Random(8)
STOPS = [play(_rng) for _ in range(GAMES)]
ALARMS = {n: 100 * sum(s is not None and s <= n for s in STOPS) / GAMES for n in range(START, END + 1)}
assert [f"{ALARMS[n]:.0f}" for n in (5, 10, 50)] == ["5", "12", "27"], [ALARMS[n] for n in (5, 10, 50)]


@figure("f3-08-until-it-works", size=(WIDE, 2.1), aspect="auto", kind="graph",
        alt="A line that rises from 5 false alarms in 100 at five readings to 12 at ten and 27 at fifty. A dashed level line at 5 "
            "is what a single test promises.")
def until_it_works(c):
    f = ph.Frame(c, (-5, 53), (0, 33))
    c.path([f(0, 31), f(0, 0), f(52, 0)], width=0.8)
    for v in (0, 10, 20, 30):
        c.path([f(-0.6, v), f(0, v)], width=0.7)
        c.text(f(-0.6, v), str(v), pos="left", gap=2)
    for v in (5, 10, 20, 30, 40, 50):
        c.tick(f(v, 0))
        c.text(f(v, 0), str(v), pos="below", gap=3)
    c.path([f(0, 5), f(52, 5)], color=GAP, width=0.8, dash="dashed")
    c.text(f(51, 7), "one test", pos="left", gap=0, color=GAP)
    line = []
    for n in range(START, END + 1):
        line += [f(n, ALARMS[n])] if n == START else [f(n, ALARMS[n - 1]), f(n, ALARMS[n])]
    c.path(line, color=MADE, width=1.3)
    for n in (5, 10, 50):
        c.point(f(n, ALARMS[n]), color=MADE, r=2.4)
    c.text(f(10.8, 10.2), "12", pos="right", gap=0, color=MADE)
    c.text(f(50, 29.4), "27", pos="center", color=MADE)
    c.text(f(1, 31.5), "false alarms in 100", pos="right", gap=0)
    c.text(f(26, -6.2), "readings in each group, so far", pos="center")
