"""A2, Chapter 1, fig:clu-energies. The energy of one mole of touches, on a scale in which each step is a factor of ten."""

import math

from _a2 import WITNESS, page, sign
from _a2_01 import lines, words

from chb.figlib import FULL, figure

H = 2.2
h, N, c0, e, R = 6.62607015e-34, 6.02214076e23, 299792458.0, 1.602176634e-19, 8.314462618
CARBON_J, PROTON_J = h * 100.6e6 * N, h * 400.2e6 * N
INFRARED_J, ELECTRON_J = h * c0 * 171500 * N, 70 * e * N
HEAT, BOND = R * 298.15, 377e3
assert abs(CARBON_J - 0.040) < 5e-4 and abs(PROTON_J - 0.160) < 5e-4 and abs(INFRARED_J - 20520) < 10 and abs(ELECTRON_J - 6.754e6) < 1e4


@figure("a2-01-range-of-energies", size=(FULL, H), aspect="auto", kind="graph",
        alt="A scale from 0.01 joule to 100 megajoules for one mole, each step a factor of ten. The carbon at 0.04 J, the proton at 0.16 J, the infrared at 20.5 kJ and the "
            "electron of the mass spectrometer at 6750 kJ. Dotted lines: the heat motion at 2.5 kJ and the C-C bond of ethane at 377 kJ.")
def energies(c):
    page(c, FULL, H)
    x = lambda v: 0.6 + 12.3 * (math.log10(v) + 2) / 10
    y = 1.55
    c.arrow((0.3, y), (13.3, y), color="ink", width=0.8)
    for k, t in enumerate(("0.01 J", "", "1 J", "", "100 J", "", "10 kJ", "", "1000 kJ", "", "")):
        c.tick((x(10.0 ** (k - 2)), y), (0, 1), length=5)
        if t:
            words(c, x(10.0 ** (k - 2)), y - 0.45, t)
    words(c, 6.7, 0.35, "energy for one mole", "mutedtext")
    for v, name in ((HEAT, "heat motion"), (BOND, "C-C bond")):
        c.segment((x(v), y), (x(v), 4.35), color="muted", width=1.0, dash="dotted")
        words(c, x(v), 4.7, name, "mutedtext")
    for who, v, name, value in (("carbon", CARBON_J, "carbon", "0.040 J"), ("proton", PROTON_J, "proton", "0.16 J"), ("infrared", INFRARED_J, "infrared", "20.5 kJ"),
                                ("mass", ELECTRON_J, "electron", "6750 kJ")):
        up = 0.9 if who != "proton" else 2.0
        c.segment((x(v), y), (x(v), y + up - 0.25), color=WITNESS[who], width=1.0)
        sign(c, who, x(v), y + up, 0.22)
        if who == "carbon":
            lines(c, x(v) - 0.05, y + 1.75, (name, value), WITNESS[who], step=0.4)
        elif who == "infrared":
            lines(c, x(v) + 0.1, y + 1.75, (name, value), WITNESS[who], step=0.4)
        else:
            lines(c, x(v) + 0.35, y + up + 0.2, (name, value), WITNESS[who], pos="right", step=0.4)
