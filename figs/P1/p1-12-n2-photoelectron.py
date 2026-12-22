"""P1, Chapter 12, fig:mag-n2-photoelectron. The photoelectron lines of N2, calculated from the measured energies, lengths and
vibrations of N2 and of three states of its ion.

The heights are the squares of the overlaps of two vibrations: that of the molecule at rest and those of the ion, both
taken as springs with the measured length and the measured frequency.
"""

import math

import numpy as np
from _p1_12 import DOWN

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CM = 1.239841984e-4                      # eV for one wave per centimetre
MASS = 14.0030740 / 2 * 1822.888486      # the reduced mass, in electron masses
REST = (1.097685, 2358.57)               # length in angstrom and frequency of N2 in 1/cm
# name, energy of the first line in eV, length and frequency of the ion
STATES = ((r"\sigma", 15.581, 1.11642, 2207.00), (r"\pi", 15.581 + 9015.57 * CM, 1.1749, 1903.70),
          (r"\sigma^*", 15.581 + 25566.04 * CM, 1.0742, 2419.84))


def vibration(v, length, wave, x):
    """The wave of a spring in its state v, normed on the grid x (angstrom)."""
    a = MASS * wave / 219474.6313        # in atomic units
    q = math.sqrt(a) * (x - length) / 0.529177
    h = [np.ones_like(q), 2 * q]
    for n in range(1, v + 1):
        h.append(2 * q * h[n] - 2 * n * h[n - 1])
    f = h[v] * np.exp(-q * q / 2)
    return f / math.sqrt(np.sum(f * f))


def train(length, wave, count=7):
    x = np.linspace(0.75, 1.55, 6001)
    ground = vibration(0, *REST, x)
    return [float(np.sum(ground * vibration(v, length, wave, x))) ** 2 for v in range(count)]


SHARES = [train(s[2], s[3]) for s in STATES]
assert [round(100 * s[0]) for s in SHARES] == [92, 27, 87], [round(100 * s[0]) for s in SHARES]


@figure("p1-12-n2-photoelectron", size=(FULL, 2.75), kind="spectrum",
        alt="A spectrum of nitrogen against the energy that frees an electron, from 15 to 20 electronvolts. At 15.58 stands one "
            "tall line with a small one beside it, marked sigma. From 16.70 on follows a train of six lines with equal "
            "steps, marked pi. At 18.75 stands one tall line with a small one, marked sigma star of the 2s orbitals.")
def spectrum(c):
    f = ph.Frame(c, (15, 20), (0, 1.25), box=(0, 0, 12.2, 4.6))
    f.axes(r"\text{energy to free an electron}", "", "eV", "", xticks=(15, 16, 17, 18, 19, 20), yticks=(), grid=False)
    es = np.linspace(15, 20, 2400)
    for (name, first, _, wave), shares in zip(STATES, SHARES, strict=True):
        y = sum(p / max(shares) * np.exp(-((es - first - v * wave * CM) / 0.028) ** 2) for v, p in enumerate(shares))
        ok = (es > first - 0.15) & (es < first + 7 * wave * CM)
        f.curve((es[ok], y[ok]), color=DOWN)
        c.label(f(first, 1.02), rf"{first:.2f}", pos="above", gap=3, size="footnotesize")
    c.label(f(15.62, 0.55), r"\sigma", pos="right", gap=5, size="large")
    c.label(f(17.18, 0.8), r"\pi\ \ \text{a train}", pos="right", gap=5)
    c.label(f(18.79, 0.55), r"\sigma^*\ \text{of 2s}", pos="right", gap=5)
