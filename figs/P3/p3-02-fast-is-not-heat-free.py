"""P3, Chapter 2, fig:acc-fast. Still nitrogen in a tube of 3 cm with a cold wall: which part of the extra temperature is left."""

import numpy as np
from _p3 import STRUT
from _p3_02 import HOT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ZEROS = np.array([2.4048256, 5.5200781, 8.6537279, 11.7915344, 14.9309177, 18.0710640, 21.2116366, 24.3524715])
ALPHA = 0.02583 / (40.347 * 29.171)         # m2/s: conductivity, mol/m3, J/(mol K), nitrogen at 298 K and 1 bar (nistfluid2026)


def left(t, r=0.015):
    """The mean extra temperature after t seconds, as a part of the first one."""
    return float(np.sum(4 / ZEROS**2 * np.exp(-(ZEROS**2) * ALPHA * t / r**2)))


SEEN = ((0.1, "after 0.1 s: 79 %"), (0.5, "after 0.5 s: 55 %"), (2.0, "after 2 s: 22 %"))
assert [round(100 * left(t)) for t, _ in SEEN] == [79, 55, 22] and round(100 * left(5)) == 4


@figure("p3-02-fast-is-not-heat-free", size=(FULL, 2.45), kind="graph", aspect="auto",
        alt="The part of the extra temperature that is left, in percent, against the time from 0 to 5 seconds. The curve falls steeply and then slowly: 79 percent after 0.1 seconds, 55 after 0.5, 22 after 2 and 4 after 5 seconds.")
def fast(c):
    ph.plot_frame(c, 0, 5.4, 0, 112, x="t", xunit="s", y="\\text{left}", yunit="\\%", xticks=(0, 1, 2, 3, 4, 5), yticks=(0, 25, 50, 75, 100))
    t = np.concatenate([np.linspace(0.02, 0.3, 50), np.linspace(0.32, 5.2, 80)])
    c.path([(0, 100), *[(a, 100 * left(a)) for a in t]], color=HOT, width=2.2)
    for a, words in SEEN:
        c.point((a, 100 * left(a)), color="ink", r=3.2)
        c.text((a, 100 * left(a)), STRUT + words.replace("%", r"\%"), pos="above right", gap=5)
