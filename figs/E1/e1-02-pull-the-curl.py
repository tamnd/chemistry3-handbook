"""E1, Chapter 2, fig:hai-pull. Two chains of a curl, dry, wet and after a perm, at rest and when somebody pulls. On the web you choose the state and pull."""

import math

from _e1 import WATER, page
from _e1_02 import STRUT, SULFUR, tint

from chb.figlib import FULL, figure

CHAIN, LONG, GAP, N = "#92602F", 2.9, 0.62, 9
STATES = (("dry", "bars hold it", 100, 100, 1, 0), ("wet", "no bar holds it", 100, 20, 0, 0), ("after a perm, wet", "the bridges hold it", 100, 80, 0, 1))


def curl(c, x, y, bend, bars, links, straight=False):
    """Two chains side by side as arcs of the angle bend, with hydrogen bonds (bars) and with sulfur bridges (links)."""
    r = LONG / math.radians(bend)

    def spot(t, d):
        a = math.radians(bend) * (t - 0.5)
        return (x + (r + d) * math.sin(a), y - r + (r + d) * math.cos(a))
    for d in (GAP / 2, -GAP / 2):
        c.path([spot(k / 30, d) for k in range(31)], color=CHAIN, width=3.2)
    for k in range(N):
        t = (k + 0.5) / N
        if links and k in (1, 4, 7):
            c.path([spot(t, -GAP / 2), spot(t, GAP / 2)], color=SULFUR, width=1.2)
            for d in (-0.11, 0.11):
                c.circle(spot(t, d), 0.12, color="ink", width=0.5, fill="#FACC15")
        elif bars:
            c.path([spot(t, -GAP / 2 + 0.1), spot(t, GAP / 2 - 0.1)], color="ink", width=2.2)


@figure("e1-02-pull-the-curl", size=(FULL, 2.35), kind="drawing",
        alt="Three states of a curl, each at rest above and under a pull below. Dry, the bars hold it and it stays bent. Wet, without bars, it goes nearly straight. "
            "After a perm three yellow bridges hold it when it is wet, and it stays bent.")
def pull(c):
    page(c, FULL, 2.35)
    for k, (words, more, rest, pulled, bars, links) in enumerate(STATES):
        x = 2.35 + 4.4 * k
        c.rounded_rect(x - 2.1, 1.4, x + 2.1, 5.75, 0.15, color=None, fill=tint(WATER, 0.96 if k == 0 else 0.8))
        curl(c, x, 5.15, rest, bars, links)
        curl(c, x, 2.95, pulled, bars, links)
        for s in (1, -1):
            a = x + s * 1.62
            c.arrow((a, 1.75), (a + s * 0.42, 1.75), color="#BE123C", width=1.8)
        c.text((x, 1.75), STRUT + "pull", color="#BE123C")
        c.text((x, 0.95), STRUT + words)
        c.text((x, 0.45), STRUT + more, color="mutedtext")
