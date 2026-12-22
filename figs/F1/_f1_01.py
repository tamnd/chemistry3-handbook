"""Shared by the figures of F1, Chapter 1: the constants, the measured values for water and the colours.

The diffusion coefficients are those of A. J. Easteal and others, 1989, as listed in Table 2 of [dietrich2018]. The viscosity is
equation 7 of [iapws2011]. Each number that the text gives from them is checked with an `assert`.
"""

import math

# The colours of the chapter. All have 4:1 or more on white.
NUMBER = "#2F6690"       # the pure number; blue
UNIT = "#B3471B"         # the unit; red-brown
WHOLE = "#0F6868"        # the quantity, or the way that counts; green
WATER = "#D6E6F2"        # water in a glass

# The constants of 2019, all exact, and the two units that are defined by them.
R = 8.31446261815324
NA = 6.02214076e23
KB = 1.380649e-23
PLANCK = 6.62607015e-34
LIGHT = 299792458.0
CHARGE = 1.602176634e-19
TORR = 101325 / 760
CAL = 4.184

# Self-diffusion of water: °C and 1e-9 m²/s (Easteal, Price, Woolf 1989).
DIFFUSION = {0: 1.130, 10: 1.536, 20: 2.022, 25: 2.296, 30: 2.590, 40: 3.240, 50: 3.968, 60: 4.772, 70: 5.646, 80: 6.582,
             90: 7.578, 100: 8.623}
D25 = DIFFUSION[25] * 1e-9


def viscosity(t):
    """The viscosity of water at 0.1 MPa in Pa s, for t in °C."""
    x = (t + 273.15) / 300
    return 1e-6 * sum(a * x ** b for a, b in ((280.68, -1.9), (511.45, -7.7), (61.131, -19.6), (0.45903, -40.0)))


assert round(1e6 * viscosity(25), 2) == 890.00
assert round(1e-4 / D25 / 3600, 1) == 12.1 and round(1e-4 / (DIFFUSION[25] * 1e9) / 1e-14, 2) == 4.36


def glass(c, x, y, w, h, level):
    """A drinking glass from the side, with its lower left corner at (x, y) and water up to `level`."""
    s = 0.06 * w
    c.polygon([(x + s * (1 - level / h), y + level), (x + s, y + 0.12), (x + w - s, y + 0.12), (x + w - s * (1 - level / h), y + level)],
              fill=WATER, color="none", width=0)
    c.path([(x, y + h), (x + s, y), (x + w - s, y), (x + w, y + h)], color="ink", width=1.3)
    c.segment((x + s * (1 - level / h), y + level), (x + w - s * (1 - level / h), y + level), color="muted", width=0.9)


def hidden_length(t, d):
    """k_B T / (viscosity times D) in nm, for t in °C and D in 1e-9 m²/s."""
    return KB * (t + 273.15) / (viscosity(t) * d * 1e-9) * 1e9


# Self-diffusion of water that stays liquid below 0 °C, and three points above it: K and 1e-9 m²/s, with 5 percent (Gillen 1972,
# Table 6 of [dietrich2018]).
COLD = {254.0: 0.438, 255.8: 0.477, 258.7: 0.553, 261.5: 0.633, 263.7: 0.700, 273.5: 1.05, 285.3: 1.58, 298.2: 2.23}
