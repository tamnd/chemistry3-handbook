"""P7, Chapter 11, fig:imp-two-ways-over-the-border. The border and its circuit."""

from _p7 import electron, ion, liquid, page, plate
from _p7_11 import METAL, STRUT, VOLTAGE, WATER, circuit, say

from chb.figlib import FULL, figure


@figure("p7-11-two-ways-over-the-border", size=(FULL, 2.2), kind="drawing",
        alt="Left: a metal at the left and a liquid at the right. Above, electrons stay at the skin and positive ions stand in front of them. Below, one electron crosses to a partner in the liquid. "
            "Right: the same as a circuit. The resistance of the liquid is in a row with two ways side by side, the layer above and the step below.")
def ways(c):
    page(c, FULL, 2.2)
    liquid(c, 1.9, 0.7, 6.2, 5.0)
    plate(c, 0.4, 0.7, 1.9, 5.0)
    for k in range(3):
        electron(c, 1.72, 3.25 + 0.55 * k)
        ion(c, 2.12, 3.25 + 0.55 * k, 1)
    say(c, (2.45, 3.8), "the layer fills", gap=2)
    electron(c, 1.5, 1.75)
    c.arrow((1.68, 1.75), (3.0, 1.75), color=VOLTAGE, width=1.3)
    c.circle((3.25, 1.75), 0.21, color=WATER, width=1.1, fill="white")
    say(c, (3.5, 1.75), "a partner takes it", gap=2)
    c.text((1.15, 0.38), STRUT + "metal", color=METAL)
    c.text((4.05, 0.38), STRUT + "liquid", color=WATER)
    a, b, s = circuit(c, 7.0, 12.9, 2.85, rise=1.05)
    say(c, (a[0], a[1] + 0.15), r"$R_\mathrm{s}$", pos="above", gap=3)
    say(c, (a[0], a[1] - 0.15), "liquid", pos="below", gap=3)
    say(c, (b[0], b[1] + 0.25), r"$C_\mathrm{d}$, the layer", pos="above", gap=3)
    say(c, (s[0], s[1] - 0.15), r"$R_\mathrm{ct}$, the step", pos="below", gap=3)
