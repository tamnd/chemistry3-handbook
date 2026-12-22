"""P2, Chapter 8, fig:pro-weak-acid-bars. What is in a solution of ethanoic acid, on a scale of powers of ten."""

import math

from _p2_08 import KA, KW, weak_h

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

WATER = 55.3                                           # mol/L, from Section 2


def species(conc):
    """The concentrations of water, HA, H3O+, A- and OH- in mol/L."""
    h = weak_h(conc)
    a = conc * KA / (h + KA)
    return WATER, conc - a, h, a, KW / h


HIGH = species(0.10)
assert [f"{x:.2g}" for x in HIGH[1:]] == ["0.099", "0.0013", "0.0013", "7.6e-12"]
NAMES = ("\\mathrm{H_2O}", "\\mathrm{CH_3COOH}", "\\mathrm{H_3O^+}", "\\mathrm{CH_3COO^-}", "\\mathrm{OH^-}")
WORDS = ("55", "0.099", "0.0013", "0.0013", "7.6 \\times 10^{-12}")


@figure("p2-08-weak-acid-bars", size=(0.9 * FULL, 2.7), kind="graph", aspect="auto",
        alt="The concentrations in ethanoic acid of 0.10 moles in a litre, on an axis of powers of ten: water 55, whole "
            "acid molecules 0.099, oxonium ions 0.0013, ethanoate ions 0.0013, hydroxide ions 7.6 times ten to the minus "
            "12.")
def weak_acid_bars(c):
    ticks = range(-12, 3, 2)
    c.segment((0, -13), (0, 2.6), width=0.8)
    for k in ticks:
        c.segment((-0.05, k), (0.05, k), width=0.8)
        c.label((-0.08, k), f"10^{{{k}}}" if k else "1", pos="left", tick=True)
        c.segment((0.05, k), (5.1, k), color="light", width=0.5)
    for i, (x, name, word) in enumerate(zip(HIGH, NAMES, WORDS, strict=True)):
        y, at = math.log10(x), 0.55 + i
        colour = "accent" if i in (2, 3) else "ink"
        c.segment((at - 0.3, y), (at + 0.3, y), color=colour, width=2.4)
        c.label((at, y + 0.12), word, pos="above", tick=True, color=colour, gap=2)
        c.label((at, -13.3), name, pos="below", gap=0, color=colour)
    c.segment((0, -13), (5.1, -13), width=0.8)
    c.text((-0.75, -5.2), "mol/L", pos="center", tick=True)
    c.view(-1.0, 5.2, -14.6, 3.2)
