"""B1, Chapter 11, fig:lip-filling. How a small ball fills: the share inside against the time in units of tau, and tau for four substances."""

import math

import numpy as np
from _b1 import page
from _b1_11 import COLD, GREY, INK, Frame, heading, say, tint
from chb.figlib import FULL, figure

H = 2.95
FOUR = (("water", 3.4e-3), ("glycerol", 5.4e-6), ("glucose", 3.0e-11), (r"$\mathrm{Na^+}$", 1.6e-13))


def words(p):
    s = 1e-4 / (3 * p)
    for unit, n in (("years", 3.156e7), ("days", 86400.0)):
        if s > n:
            return f"{s / n:.1f} {unit}" if unit == "years" else f"{s / n:.0f} {unit}"
    return f"{s:.2f} s" if s < 1 else f"{s:.0f} s"


@figure("b1-11-filling-a-ball", size=(FULL, H), kind="graph",
        alt="The share inside in percent against the time in units of tau. The curve rises fast and then more slowly: 63 percent at 1, 95 percent at 3, 99 percent at 5. Beside it four small balls get fuller. Right a list of tau for a ball of 1 micrometre: water 0.01 s, glycerol 6 s, glucose 13 days, sodium ion 6.6 years.")
def f(c):
    page(c, FULL, H)
    g = Frame(c, (1.35, 1.35, 8.35, 5.5), (0, 6), (0, 100), range(7), (0, 50, 100), r"time in units of $\tau$", "")
    share = lambda t: 100 * (1 - math.exp(-t))
    g.curve(c, np.linspace(0, 6, 121), share, COLD, 2.2)
    for t, w in ((1, r"63 \%"), (3, r"95 \%"), (5, r"99 \%")):
        p = g(t, share(t))
        c.segment(g(t, 0), p, color=GREY, width=0.7, dash="dashed")
        c.circle(p, 0.1, color=COLD, fill=COLD)
        say(c, p[0] + 0.15, p[1] - 0.4, w, "ink", "right")
    for t in (0, 1, 3, 5):
        c.circle((g(t, 0)[0] + (0.1 if t == 0 else 0), 5.98), 0.25, color=INK, width=1.0, fill=tint(COLD, 1 - 0.75 * share(t) / 100))
    say(c, 1.4, 6.6, r"inside, \% of outside", "ink", "right")
    x = 9.5
    heading(c, x, 6.42, r"$\tau$ for $r$ = 1 µm", "ink", "right")
    for k, (name, p) in enumerate(FOUR):
        y = 5.4 - 0.85 * k
        c.segment((x, y - 0.42), (13.2, y - 0.42), color="light", width=0.6)
        say(c, x, y, name, "ink", "right")
        say(c, 13.2, y, words(p), "ink", "left")
