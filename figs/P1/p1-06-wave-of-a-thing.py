"""P1, Chapter 6, fig:orb-wave-of-a-thing. Wavelengths on a scale of powers of ten, against the sizes of things: h/(mv) for a
ball, a molecule of C60 (venugopalan2012: 2.8 pm), a hydrogen molecule at room temperature, and electrons."""

import math

from _p1_06 import H, NEG, wavelength

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

U, KB = 1.66053906892e-27, 1.380649e-23
BALL = H / (0.1 * 10)
V2 = math.sqrt(8 * KB * 298.15 / (math.pi * 2.016 * U))
H2 = H / (2.016 * U * V2)
assert f"{BALL:.1e}" == "6.6e-34" and round(V2, -1) == 1770 and round(H2 * 1e12) == 112
WAVES = ((BALL, "a ball of 100 g", "at 10 m/s", 0), (2.8e-12, "C₆₀", "", 0), (H2, "H₂ at 25 °C", "", 1),
         (wavelength(54) * 1e-12, "electron, 54 V", "", 0))
THINGS = ((1.7e-15, "a proton"), (1.06e-10, "an atom"), (2.8e-7, "the two slits"), (7e-2, "the ball"))


def at(metres):
    """The place on the scale; the scale is broken between ten to the minus 33 and ten to the minus 16."""
    k = math.log10(metres)
    return k if k > -16.5 else k + 15.2


@figure("p1-06-wave-of-a-thing", size=(FULL, 1.95), kind="graph",
        alt="A scale of lengths in metres with one mark for each power of ten. A piece is cut out between ten to the minus 33 "
            "and ten to the minus 15. Above the scale stand wavelengths: a ball of 100 grams at 7 times ten to the minus 34, "
            "a beam of C60 at 3 times ten to the minus 12, a hydrogen molecule and an electron of 54 volts near ten to the "
            "minus 10. Below it stand sizes: a proton near ten to the minus 15, an atom at ten to the minus 10, the two "
            "slits at 3 times ten to the minus 7, and the ball near ten to the minus 1.")
def wave_of_a_thing(c):
    k0 = 0.78
    c.segment((-19.4 * k0, 0), (-17.35 * k0, 0), color="ink", width=0.8)
    c.segment((-16.75 * k0, 0), (0.4 * k0, 0), color="ink", width=0.8)
    for x in (-17.35, -16.75):
        c.segment((x * k0 - 0.1, -0.18), (x * k0 + 0.1, 0.18), color="ink", width=0.8)
    for k in (-34, -33, *range(-16, 1)):
        x = (k if k > -17 else k + 15.2) * k0
        big = k in (-34, -15, -10, -5, 0)
        c.segment((x, -0.07 - 0.05 * big), (x, 0.07 + 0.05 * big), color="ink", width=0.7)
        if big:
            c.label((x, -0.12), "1\\ \\mathrm{m}" if k == 0 else f"10^{{{k}}}", pos="below", gap=2, size="footnotesize")
    for w, one, two, up in WAVES:
        x = at(w) * k0
        c.arrow((x, 0.75 + 0.55 * up), (x, 0.08), color=NEG, width=1.0)
        side = "above right" if one[0] == "e" else "above"
        c.text((x, 0.75 + 0.55 * up), one, pos=side, gap=2 + (10 if two else 0), color=NEG, size="footnotesize")
        if two:
            c.text((x, 0.75 + 0.55 * up), two, pos=side, gap=2, color=NEG, size="footnotesize")
    for d, words in THINGS:
        x = at(d) * k0
        c.arrow((x, -1.15), (x, -0.62 if abs(math.log10(d) % 5) < 0.4 or d < 1e-14 else -0.1), color="ink", width=0.8)
        c.text((x, -1.15), words, pos="below", gap=2, size="footnotesize")
    c.text((0.4 * k0, 0.95), "wavelengths", pos="left", gap=0, color=NEG)
    c.text((-16.9 * k0, -1.15), "sizes", pos="below left", gap=2)
