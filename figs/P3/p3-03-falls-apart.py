"""P3, Chapter 3, fig:tab-falls. The broken share of pure steam and of pure carbon dioxide at 1 bar."""

import numpy as np
from _p3_03 import CAR, GASES, OX, page, physics, words

from chb.figlib import FULL, figure

W = 0.95 * FULL


def logk(gas, T):
    """log10 of the constant of formation, straight in 1/T between the lines of the table."""
    rows = GASES[gas]
    for a, b in zip(rows, rows[1:]):
        if a[0] <= T <= b[0]:
            x = (1 / T - 1 / a[0]) / (1 / b[0] - 1 / a[0])
            return a[3] + x * (b[3] - a[3])
    raise ValueError(T)


def broken(K):
    """The share x with K = x/(1 - x) * sqrt(x/(2 + x)), the pure gas at 1 bar."""
    lo, hi = 0.0, 1.0
    for _ in range(80):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if x / (1 - x) * (x / (2 + x)) ** 0.5 < K else (lo, x)
    return x


def share(gas, T):
    return broken(10 ** ((logk("CO", T) if gas == "CO2" else 0) - logk(gas, T)))


@figure("p3-03-falls-apart", size=(W, 2.9), aspect="auto", kind="graph",
        alt="The broken share in percent against temperature from 1500 to 3500 K. Carbon dioxide: 1.6 at 2000 K, 16 at 2500 and 44 at 3000. Water: 0.6 at 2000 K, "
            "4 at 2500 and 14 at 3000.")
def falls(c):
    page(c, W, 2.9)
    v = {(g, T): 100 * share(g, T) for g in ("CO2", "H2O") for T in (2000, 2500, 3000)}
    print({k: round(x, 2) for k, x in v.items()})
    assert 1 < v["CO2", 2000] < 2 and 0.4 < v["H2O", 2000] < 1 and 40 < v["CO2", 3000] < 50
    f = physics.Frame(c, (1500, 3500), (0, 80), box=(1.2, 1.1, 12.2, 6.6))
    f.axes("", "", "", "", xticks=(1500, 2000, 2500, 3000, 3500), yticks=(0, 20, 40, 60, 80))
    T = np.linspace(1500, 3500, 160)
    for g, name, col, dash, at in (("CO2", r"$\mathrm{CO_2 \rightarrow CO + \frac{1}{2}O_2}$", CAR, "solid", (2560, 48)),
                                   ("H2O", r"$\mathrm{H_2O \rightarrow H_2 + \frac{1}{2}O_2}$", OX, "dashed", (3290, 7))):
        c.path([tuple(f(t, 100 * share(g, t))) for t in T], color=col, width=2.0, dash=dash)
        words(c, *f(*at), name, col)
        for t in (2000, 2500, 3000):
            c.circle(tuple(f(t, v[g, t])), 0.08, n=20, fill=col, color=None)
    c.text((0.1, 7.0), r"\strut broken share in \%", color="mutedtext", pos="right", gap=0)
    words(c, 6.8, 0.35, "temperature in K")
