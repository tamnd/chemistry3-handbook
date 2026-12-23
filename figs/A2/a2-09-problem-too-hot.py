"""A2, Chapter 9, fig:exh-too-hot. The two CH3 signals of N,N-dimethylmethanamide at 60 MHz for five measured rates."""

import numpy as np
from _a2_09 import FULL, PROTON, STRUT, exchange, figure, page

RATES = ((80, 0.94), (103, 5.23), (111, 9.61), (119, 15.61), (128, 29.20))
APART, LEFT, RIGHT, LINE = 8.5, 0.5, 0.75, 0.6     # Hz: the distance at 119 degrees, the two couplings to H-C=O and the full width of the paper


def two_methyls(nu, rate):
    """One half of the molecules has the hydrogen of H-C=O up, the other half has it down. Each half is an exchange of its own."""
    y = 0
    for up in (1, -1):
        y = y + exchange(nu - up * (LEFT + RIGHT) / 4, APART + up * (LEFT - RIGHT) / 2, rate, LINE)
    return y


NU = np.linspace(10, -10, 2001)
top = two_methyls(NU, 15.61)
assert abs(1 - top[1000] / top.max() - 0.05) < 0.005


@figure("a2-09-problem-too-hot", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Five small curves side by side for 80, 103, 111, 119 and 128 degrees. Two sharp split lines at 80 degrees grow broad at 103, lean to each other at 111, are one hill with a "
            "nearly flat top at 119 and one narrower hill at 128.")
def hot(c):
    page(c, FULL, 2.2)
    for k, (celsius, rate) in enumerate(RATES):
        x0 = 0.2 + 2.66 * k
        c.segment((x0, 1.2), (x0 + 2.4, 1.2), color="ink", width=0.6)
        y = two_methyls(NU, rate)
        c.path([(x0 + (10 - a) / 20 * 2.4, 1.2 + 2.8 * b) for a, b in zip(NU, y / y.max(), strict=True)], color=PROTON, width=1.1)
        for hz in (5, 0, -5):
            x = x0 + (10 - hz) / 20 * 2.4
            c.tick((x, 1.2), (0, 1), length=5)
            c.text((x, 0.88), STRUT + f"${hz}$", color="mutedtext")
        c.text((x0 + 1.2, 5.1), STRUT + f"{celsius} °C")
        c.text((x0 + 1.2, 4.6), STRUT + f"$k$ = {rate:.2f}", color="mutedtext")
    c.text((6.73, 0.3), STRUT + "distance from the middle in Hz")
