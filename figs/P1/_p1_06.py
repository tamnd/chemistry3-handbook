"""Shared by the figures of P1, Chapter 6: the constants, the wavelength of an electron, the pattern behind two slits with
the sizes of bach2013, dots that the program draws by chance from a density, and a canvas in centimetres for many dots.

Each number that the text gives is checked here with an `assert`.
"""

import math
import random

H, ME, QE, C = 6.62607015e-34, 9.1093837139e-31, 1.602176634e-19, 299792458.0
A0 = 52.9177210544                        # pm
RYD = 13.605693                           # eV, a nucleus that cannot move
E1 = 13.598433                            # eV, measured for hydrogen
HC = H * C / QE * 1e9                     # eV nm

NEG = "#1D4ED8"                           # an electron, as in Chapters 4 and 5
GLASS = "#DCE7F2"
SHADE = "#6B7280"


def wavelength(volts):
    """The wavelength in pm of an electron after this voltage (no relativity: 0.03 percent at 600 V)."""
    return H / math.sqrt(2 * ME * QE * volts) * 1e12


def speed(volts):
    return math.sqrt(2 * QE * volts / ME)


assert round(wavelength(54), 1) == 166.9 and round(wavelength(600), 1) == 50.1 and round(wavelength(100), 1) == 122.6
assert f"{speed(54):.2e}" == "4.36e+06" and f"{speed(600):.2e}" == "1.45e+07"

SLIT, GAP = 50.0, 280.0                   # nm: the width of a slit, and the distance of the two slits (bach2013)


def stripes(u):
    """The density of the dots behind two slits, 1 in the middle; u is the extra way in wavelengths."""
    a = math.pi * u * SLIT / GAP
    one = 1.0 if abs(a) < 1e-9 else (math.sin(a) / a) ** 2
    return one * math.cos(math.pi * u) ** 2


def dots(count, seed=6, edge=2.6):
    """Places (u, y) of electrons one after the other: u from the pattern, y from a round hill of the height of the beam."""
    rnd = random.Random(seed)
    out = []
    while len(out) < count:
        u = rnd.uniform(-edge, edge)
        if rnd.random() < stripes(u):
            y = rnd.gauss(0, 0.42)
            if abs(y) < 1:
                out.append((u, y))
    return out


def page(c, width, height):
    """The canvas is now in centimetres on the page, with (0, 0) at the lower left: needed for `speckle`."""
    c.window = (0.0, width, 0.0, height)
    c.fixed = 1.0


def speckle(c, pts, colour=NEG, size=0.9, layer=2):
    """Thousands of small round dots, as a few long paths, so that the file stays small. Only after `page`."""
    pts = list(pts)
    for i in range(0, len(pts), 400):
        body = " ".join(f"({x:.3f},{y:.3f})--+(0.002,0)" for x, y in pts[i:i + 400])
        c.raw(f"\\draw[draw={{rgb,255:red,{int(colour[1:3], 16)};green,{int(colour[3:5], 16)};blue,{int(colour[5:7], 16)}}},"
              f"line cap=round,line width={size}pt] {body};", layer=layer)
