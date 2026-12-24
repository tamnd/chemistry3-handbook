"""T1, Chapter 6, Section 2. The compression factor of three gases at 25 °C, by our own polynomials in the pressure. They were
fitted to Z = pV/(RT) from the NIST Chemistry WebBook (see refs/nistgasesz2026.yaml) and differ from it by less than 0.0004."""

from _t1 import page
from _t1_06 import GREY, WARM, plot, words

from chb.figlib import FULL, figure

H = 3.5
PURPLE = "#6D28D9"
Z = {"methane": (-0.177211623, 0.039401287, -0.060461617, 0.081042799, -0.039435252, 0.009303365, -0.001082069, 4.9556e-05),
     "nitrogen": (-0.0196786, 0.0218224, 0.0032218, -0.0013846, 0.0001236),
     "hydrogen": (0.0583424, 0.0019521, -0.0001771, 0.0000016)}
INK = {"methane": WARM, "nitrogen": "#1F6FB8", "hydrogen": PURPLE}


def factor(gas, p):
    """The compression factor of a gas at 25 °C and p bar, up to 400 bar."""
    return 1 + sum(a * (p / 100) ** (k + 1) for k, a in enumerate(Z[gas]))


assert [round(factor(gas, 100), 3) for gas in Z] == [0.852, 1.004, 1.060]
assert [round(factor(gas, 300), 3) for gas in Z] == [0.913, 1.142, 1.188]


@figure("t1-06-compression-factor", size=(FULL, H), kind="graph",
        alt="A graph of the compression factor against the pressure from 0 to 400 bar, at 25 degrees Celsius. A grey level line at 1 is the ideal gas. Hydrogen rises at once and reaches 1.25. Nitrogen stays near 1 until about 100 bar and then rises to 1.25. Methane falls to 0.82 near 170 bar, climbs again and crosses 1 near 370 bar.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.45, 12.4, 7.75), (0, 400), (0.8, 1.3), range(0, 401, 100), (0.8, 0.9, 1.0, 1.1, 1.2, 1.3), "whole pressure, bar", "$Z$", True,
              ytick=lambda v: f"{v:.1f}")
    c.segment(at(0, 1), at(400, 1), color=GREY, width=2.2)
    words(c, *at(250, 1.017), "the ideal gas", colour="mutedtext")
    for gas in Z:
        c.curve([at(5 * k, factor(gas, 5 * k)) for k in range(81)], color=INK[gas], width=1.8)
    words(c, *at(155, 1.125), "hydrogen", colour=INK["hydrogen"])
    words(c, *at(236, 1.062), "nitrogen", pos="right", colour=INK["nitrogen"])
    words(c, *at(118, 0.862), "methane", pos="right", colour=WARM)
    words(c, *at(172, 0.945), ["smaller than", "the law says"], colour="mutedtext")
    words(c, *at(50, 1.25), ["larger than", "the law says"], colour="mutedtext")
